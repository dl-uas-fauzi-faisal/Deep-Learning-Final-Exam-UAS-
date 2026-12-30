"""Baseline Tugas 3: 12 produk training terpopuler, sama untuk semua pelanggan.

Dari folder code/, setelah prepare_data:
    python -m t3_rekomendasi.baseline

Popularitas = jumlah order training yang memuat produk itu. Hanya transaksi
sebelum 1 November 2025 yang dihitung, jadi target validasi tidak ikut.
"""
import json
import os
import subprocess
import time
from pathlib import Path

import polars as pl

from common.metrics import per_case_scores, summarize
from t3_rekomendasi.prepare_data import DATA_DIR, OUT_DIR, SEED, VAL_CUTOFF, train_parts

K = 12
RESULTS_DIR = Path(__file__).resolve().parents[1] / "results"


def popular_products(product_index, since=None, k=K, data_dir=DATA_DIR):
    """product_idx terpopuler sebelum cutoff validasi. Seri diputus dengan product_idx terkecil."""
    rows = pl.scan_parquet(train_parts(data_dir)).filter(pl.col("timestamp") < VAL_CUTOFF)
    if since is not None:
        rows = rows.filter(pl.col("timestamp") >= since)
    counts = rows.group_by("product_id").len().collect().join(product_index, on="product_id")
    return counts.sort(["len", "product_idx"], descending=[True, False])["product_idx"].head(k).to_list()


def load_val_targets(product_index, data_dir=DATA_DIR):
    """case_id -> daftar product_idx. Dipakai hanya untuk menghitung skor."""
    target = pl.read_csv(data_dir / "target_validation.csv").join(product_index, on="product_id", how="left")
    if target["product_idx"].null_count():
        raise ValueError("Ada target validasi di luar kandidat")
    return dict(target.group_by("case_id").agg("product_idx").iter_rows())


def evaluate(rankings, targets, val_cases):
    """Skor seluruh kasus dan per segmen panjang riwayat, plus skor tiap kasus."""
    scores = per_case_scores(rankings, targets, K)
    prior = dict(val_cases.select("case_id", "n_prior_orders").iter_rows())
    n_prior = pl.Series([prior[c] for c in scores["case_id"]]).to_numpy()
    summary = {
        "all": {**summarize(scores), "n": len(n_prior)},
        "one_prior_order": {**summarize(scores, n_prior == 1), "n": int((n_prior == 1).sum())},
        "more_than_one": {**summarize(scores, n_prior > 1), "n": int((n_prior > 1).sum())},
    }
    return summary, scores


def main():
    index = pl.read_csv(OUT_DIR / "product_index.csv", schema_overrides={"product_idx": pl.Int32})
    val_cases = pl.read_parquet(OUT_DIR / "val_cases.parquet")
    targets = load_val_targets(index)
    start = time.time()
    top = popular_products(index)
    seconds = time.time() - start
    summary, _ = evaluate({c: top for c in val_cases["case_id"]}, targets, val_cases)
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                            cwd=Path(__file__).parent).stdout.strip()
    result = {
        "task": "t3", "run": "baseline", "metric_primary": "map@12", "scores": summary,
        "expected_effect": "Skor rendah dan hampir sama di kedua segmen, karena rankingnya tidak "
                           "memakai riwayat pelanggan dan 12 produk hanya sebagian kecil dari 120.000 kandidat.",
        "observed_effect": f"MAP@12 {summary['all']['map@12']:.4f} pada semua kasus, "
                           f"{summary['one_prior_order']['map@12']:.4f} untuk satu order sebelumnya dan "
                           f"{summary['more_than_one']['map@12']:.4f} untuk lebih dari satu.",
        "train_seconds": round(seconds, 1), "hardware": os.environ.get("HARDWARE", "CPU"), "seed": SEED,
        "n_train": pl.scan_parquet(train_parts()).select(pl.len()).collect().item(),
        "sampling": "Seluruh baris transaksi training, tanpa sampel", "pretrained": "", "commit": commit,
    }
    RESULTS_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / "t3_baseline.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    return result


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, ensure_ascii=False))
