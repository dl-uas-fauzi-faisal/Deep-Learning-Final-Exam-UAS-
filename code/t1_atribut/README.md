# Tugas 1: atribut pakaian dari gambar

`t1_atribut.ipynb` mencakup pemeriksaan data, embedding CLIP, baseline, model utama, satu eksperimen, analisis kesalahan, pembekuan model, dan pembuatan `atribut.csv`.

## Menjalankan di Colab

1. Buat pintasan `DL1_Mahasiswa.zip` di `MyDrive/UAS_DL/`.
2. Pilih runtime **T4 GPU**, lalu **Run all**.
3. Jika sesi putus, jalankan **Run all** lagi. Training dilanjutkan dari epoch terakhir yang tersimpan.

Hasil tersimpan di `MyDrive/UAS_DL/artifacts/t1/`.

## Menjalankan di luar Colab

`DATA_ROOT` adalah folder induk yang berisi `DL1_Mahasiswa.zip`.

```bash
DATA_ROOT=/path/data ARTIFACT_ROOT=/path/artifacts \
  jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 t1_atribut.ipynb --output t1_atribut_run.ipynb
```

| Pengaturan | Nilai |
|---|---|
| Seed | 42 |
| Baseline | CLIP ViT-B/32 dibekukan, tiga head linear |
| Model utama | `convnext_tiny.fb_in22k_ft_in1k`, semua layer dilatih, 4 epoch |
| Perubahan terkontrol | Cross-entropy berbobot kelas |
| Metrik utama | Rata-rata macro-F1 kategori, warna, dan motif |

Versi data: DL1 versi 2 (4,84 GB). DL1 dan DL2 harus sama-sama versi 2.
