# Tugas 3-A: data, metrik, dan baseline

| File | Isi |
|---|---|
| `t3a_data.ipynb` | Pemeriksaan data, penjelasan metode, metrik, baseline, dan hasilnya |
| `prepare_data.py` | Membentuk file kontrak di `ARTIFACT_ROOT/t3/` |
| `baseline.py` | Baseline 12 produk terpopuler, menulis `results/t3_baseline.json` |
| `test_prepare_data.py` | Uji dengan transaksi buatan |
| `../common/metrics.py` | MAP@12, Recall@12, hit rate@12, beserta ujinya |

## Menjalankan

`DATA_ROOT` adalah folder yang memuat `DL3_Mahasiswa` hasil ekstrak. Tidak perlu GPU.

```bash
cd code
pip install polars pyarrow numpy matplotlib pytest
export DATA_ROOT=/path/data ARTIFACT_ROOT=/path/artifacts
python -m pytest                              # uji
python -m t3_rekomendasi.prepare_data         # sekitar 10 detik di CPU 4 core
python -m t3_rekomendasi.baseline
python -m t3_rekomendasi.prepare_data --test  # hanya setelah tag t3-freeze
```

## Catatan untuk T3-B

- `order_idx` dimulai dari 1 (order terlama setelah dipotong ke 20 order), 0 untuk padding. Barang dalam satu order bernomor sama.
- `train_examples.parquet` sudah diacak dengan seed 42. `train_examples_dev.parquet` adalah 100.000 baris pertamanya.
- Contoh dibentuk dari cutoff semu 1 Agustus, 1 September, dan 1 Oktober 2025, target dalam 28 hari, sama seperti definisi kasus validasi.
- Untuk eksperimen urutan acak: `prepare_data.shuffle_orders(df, seed=42)`, dipakai pada data training dan validasi.
- Untuk skor: `baseline.evaluate(rankings, targets, val_cases)`, dengan `rankings` berupa `{case_id: [12 product_idx]}`. Hasilnya sudah dipisah untuk satu order dan lebih dari satu order.
