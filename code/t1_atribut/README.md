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

## Hasil

Diukur pada 15.000 gambar validasi, Colab Tesla T4, seed 42. Sumber angka: `code/results/t1_*.json`.

| Model | Macro-F1 rata-rata | Kategori | Warna | Motif | Tiga atribut benar | Waktu training |
|---|---|---|---|---|---|---|
| Baseline CLIP + linear | 0,7628 | 0,6333 | 0,8979 | 0,7571 | 45,1% | 10 detik (+757 detik embedding) |
| ConvNeXt-Tiny | 0,9870 | 0,9961 | 0,9690 | 0,9959 | 96,1% | 39,6 menit |
| ConvNeXt-Tiny, loss berbobot kelas | 0,9871 | 0,9960 | 0,9694 | 0,9958 | 96,1% | 39,1 menit |

Model final adalah run berbobot kelas (SHA-256 berawalan `f5c2b4d89def`) sesuai aturan skor validasi tertinggi. Selisihnya dengan model tanpa bobot tidak bermakna: +0,0001, interval bootstrap 95% -0,0005 sampai +0,0006.

`color_check.py` membuat `figures/color_overlap.png`. `figures/metric_limitation.jpg` disusun ulang dari keluaran notebook karena judul aslinya bertumpuk.
