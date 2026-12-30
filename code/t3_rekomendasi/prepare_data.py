"""T3-A: membentuk data Tugas 3 sesuai kontrak file di KONTEKS_UAS_DL.md bagian 5.

Pemakaian, dari folder code/:
    python -m t3_rekomendasi.prepare_data          # product_index, train, dev, val
    python -m t3_rekomendasi.prepare_data --test   # test_cases, hanya setelah tag t3-freeze

Variabel lingkungan: DATA_ROOT (folder yang memuat DL3_Mahasiswa) dan ARTIFACT_ROOT.
"""
import argparse
import json
import os
import subprocess
import time
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl

SEED = 42
MAX_ORDERS = 20          # riwayat dipotong ke 20 order terakhir
TARGET_WINDOW_DAYS = 28  # sama dengan definisi kasus di PETUNJUK.md
N_DEV = 100_000
VAL_CUTOFF = datetime(2025, 11, 1)
# Tiga bulan terakhir sebelum cutoff validasi. Jendela 28 hari terakhir selesai
# sebelum 1 November, jadi tidak ada target training yang masuk periode validasi.
TRAIN_CUTOFFS = [datetime(2025, 8, 1), datetime(2025, 9, 1), datetime(2025, 10, 1)]

DATA_DIR = Path(os.environ.get("DATA_ROOT", ".")) / "DL3_Mahasiswa"
OUT_DIR = Path(os.environ.get("ARTIFACT_ROOT", "artifacts")) / "t3"


def build_product_index(data_dir=DATA_DIR):
    """product_idx 1..120000 menurut urutan product_id. Indeks 0 khusus padding."""
    products = pl.read_csv(data_dir / "kandidat.csv")["product_id"].sort()
    return pl.DataFrame({
        "product_idx": np.arange(1, len(products) + 1, dtype=np.int32),
        "product_id": products,
    })


def load_orders(path, product_index):
    """Satu baris per order: pelanggan, waktu, dan daftar product_idx.

    Isi order diurutkan menurut product_idx hanya agar hasilnya deterministik.
    Urutan itu tidak punya arti.
    """
    rows = pl.read_parquet(path, columns=["customer_id", "order_id", "timestamp", "product_id"])
    rows = rows.join(product_index, on="product_id", how="left")
    if rows["product_idx"].null_count():
        raise ValueError(f"Ada produk di luar kandidat pada {path}")
    return (
        rows.sort("customer_id", "timestamp", "order_id", "product_idx")
        .group_by("customer_id", "timestamp", "order_id", maintain_order=True)
        .agg(pl.col("product_idx").alias("basket"))
    )


def build_histories(orders, cutoff, max_orders=MAX_ORDERS):
    """Riwayat tiap pelanggan sebelum `cutoff`, dari order terlama ke terbaru.

    `order_idx` dimulai dari 1 setelah pemotongan (0 dibiarkan untuk padding).
    `n_prior_orders` dihitung sebelum pemotongan.
    """
    return (
        orders.filter(pl.col("timestamp") < cutoff)
        .sort("customer_id", "timestamp", "order_id")
        .with_columns(
            pl.len().over("customer_id").cast(pl.Int32).alias("n_prior_orders"),
            pl.int_range(pl.len(), dtype=pl.Int32).over("customer_id").alias("pos"),
        )
        .with_columns((pl.col("n_prior_orders") - max_orders).clip(0).alias("dropped"))
        .filter(pl.col("pos") >= pl.col("dropped"))
        .with_columns((pl.col("pos") - pl.col("dropped") + 1).cast(pl.Int32).alias("order_idx"))
        .explode("basket")
        .group_by("customer_id", maintain_order=True)
        .agg(
            pl.col("basket").alias("items"),
            pl.col("order_idx"),
            pl.col("n_prior_orders").first(),
        )
    )


def first_orders(orders, cutoff, window_days=TARGET_WINDOW_DAYS):
    """Isi order pertama tiap pelanggan dalam `window_days` hari sejak cutoff."""
    end = cutoff + timedelta(days=window_days)
    return (
        orders.filter((pl.col("timestamp") >= cutoff) & (pl.col("timestamp") < end))
        .sort("customer_id", "timestamp", "order_id")
        .group_by("customer_id", maintain_order=True)
        .agg(pl.col("basket").first().alias("target"))
    )


def build_examples(orders, cutoff):
    """Contoh training untuk satu cutoff semu, dibentuk seperti kasus validasi."""
    return build_histories(orders, cutoff).join(
        first_orders(orders, cutoff), on="customer_id", how="inner"
    )


def finalize(df, has_target):
    """Tipe dan urutan kolom persis seperti kontrak."""
    cols = [] if has_target else ["case_id"]
    cols += ["customer_id", "items", "order_idx", "n_prior_orders"]
    cols += ["target"] if has_target else []
    return df.with_columns(pl.col("customer_id").cast(pl.String)).select(cols)


def attach_cases(cases, histories):
    """Satu baris per kasus, urut seperti file kasus. Tanpa riwayat = daftar kosong."""
    empty = pl.lit([], dtype=pl.List(pl.Int32))
    df = cases.select("case_id", pl.col("customer_id").cast(pl.Int32)).join(
        histories, on="customer_id", how="left", maintain_order="left"
    )
    return df.with_columns(
        pl.col("items").fill_null(empty),
        pl.col("order_idx").fill_null(empty),
        pl.col("n_prior_orders").fill_null(0),
    )


def shuffle_orders(df, seed=SEED):
    """Acak urutan order di tiap riwayat untuk eksperimen urutan.

    Dipanggil pada data yang sudah dipotong ke 20 order, jadi kedua model melihat
    produk yang sama. Isi setiap order dan targetnya tidak berubah. Order diberi
    nomor baru 1..n sesuai urutan acaknya.
    """
    df = df.with_row_index("_row")
    items = df.select("_row", "items", "order_idx").explode("items", "order_idx").drop_nulls()
    orders = items.select("_row", "order_idx").unique().sort("_row", "order_idx")
    key = np.random.default_rng(seed).random(len(orders))
    orders = orders.with_columns(pl.Series("_key", key)).with_columns(
        pl.col("_key").rank("ordinal").over("_row").cast(pl.Int32).alias("_new")
    )
    shuffled = (
        items.join(orders, on=["_row", "order_idx"], how="left")
        .sort("_row", "_new", "items")
        .group_by("_row", maintain_order=True)
        .agg(pl.col("items"), pl.col("_new").alias("order_idx"))
    )
    columns = [c for c in df.columns if c != "_row"]
    empty = pl.lit([], dtype=pl.List(pl.Int32))
    return (
        df.drop("items", "order_idx")
        .join(shuffled, on="_row", how="left", maintain_order="left")
        .with_columns(pl.col("items").fill_null(empty), pl.col("order_idx").fill_null(empty))
        .select(columns)
    )


def train_parts(data_dir=DATA_DIR):
    parts = sorted((data_dir / "train").glob("part-*.parquet"))
    if len(parts) != 20:
        raise FileNotFoundError(f"Harus ada 20 bagian train di {data_dir}, ditemukan {len(parts)}")
    return parts


def read_cases(path):
    return pl.read_csv(path, schema_overrides={"case_id": pl.String, "customer_id": pl.Int32})


def build_train_and_val(data_dir=DATA_DIR, out_dir=OUT_DIR):
    start = time.time()
    out_dir.mkdir(parents=True, exist_ok=True)
    index = build_product_index(data_dir)
    index.write_csv(out_dir / "product_index.csv")

    val_cases = read_cases(data_dir / "validation.csv")
    examples, val_hist = [], []
    # Semua riwayat satu pelanggan ada di satu bagian, jadi aman diproses per bagian.
    for path in train_parts(data_dir):
        orders = load_orders(path, index)
        if orders["timestamp"].max() >= VAL_CUTOFF:
            raise ValueError(f"{path} memuat transaksi setelah cutoff validasi")
        for cutoff in TRAIN_CUTOFFS:
            examples.append(build_examples(orders, cutoff).with_columns(pl.lit(cutoff).alias("cutoff")))
        val_orders = orders.filter(pl.col("customer_id").is_in(val_cases["customer_id"].implode()))
        val_hist.append(build_histories(val_orders, VAL_CUTOFF))

    train = pl.concat(examples).sort("cutoff", "customer_id")
    per_cutoff = train.group_by("cutoff").len().sort("cutoff")
    # Diacak sekali. Baris pertama N_DEV dengan demikian adalah sampel acak.
    train = train[np.random.default_rng(SEED).permutation(len(train))]
    single = int((train["n_prior_orders"] == 1).sum())
    train = finalize(train, has_target=True)
    train.write_parquet(out_dir / "train_examples.parquet")
    train.head(N_DEV).write_parquet(out_dir / "train_examples_dev.parquet")

    val = finalize(attach_cases(val_cases, pl.concat(val_hist)), has_target=False)
    val.write_parquet(out_dir / "val_cases.parquet")

    meta = {
        "n_train": len(train), "n_dev": N_DEV, "n_val": len(val), "seed": SEED,
        "max_orders": MAX_ORDERS, "target_window_days": TARGET_WINDOW_DAYS,
        "n_per_cutoff": {str(c.date()): n for c, n in per_cutoff.iter_rows()},
        "n_train_single_order": single,
        "seconds": round(time.time() - start, 1),
    }
    (out_dir / "data_meta.json").write_text(json.dumps(meta, indent=2))
    return meta


def require_freeze():
    tag = subprocess.run(["git", "tag", "-l", "t3-freeze"], capture_output=True, text=True,
                         cwd=Path(__file__).parent).stdout.strip()
    if tag != "t3-freeze":
        raise SystemExit("Belum ada tag t3-freeze. Data test tidak boleh dibuka sebelum model dibekukan.")


def build_test(data_dir=DATA_DIR, out_dir=OUT_DIR):
    require_freeze()
    index = build_product_index(data_dir)
    cases = read_cases(data_dir / "test.csv")
    ids = cases["customer_id"].implode()
    parts = [load_orders(p, index).filter(pl.col("customer_id").is_in(ids)) for p in train_parts(data_dir)]
    parts.append(load_orders(data_dir / "riwayat_tambahan_test.parquet", index))
    histories = build_histories(pl.concat(parts), datetime(2025, 12, 1))
    test = finalize(attach_cases(cases, histories), has_target=False)
    test.write_parquet(out_dir / "test_cases.parquet")
    return {"n_test": len(test), "n_without_history": int((test["n_prior_orders"] == 0).sum())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true", help="buat test_cases (butuh tag t3-freeze)")
    args = parser.parse_args()
    print(json.dumps(build_test() if args.test else build_train_and_val(), indent=2))
