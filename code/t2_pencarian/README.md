# Tugas 2: pencarian produk dari deskripsi pembeli

`t2_pencarian.ipynb` mencakup pemeriksaan data, metrik, baseline CLIP, training model teks dan gambar, satu eksperimen, analisis kesalahan, dan pembuatan `pencarian.csv`.

## Menjalankan di Colab

1. Taruh `DL1_Mahasiswa.zip` dan `DL2_Mahasiswa.zip` di `MyDrive/UAS_DL/`.
2. Pilih runtime **T4 GPU**, lalu **Run all**. Run penuh sekitar 1,5 jam.
3. Jika sesi putus, jalankan **Run all** lagi. Training gambar dilanjutkan dari epoch terakhir yang tersimpan.
4. Prediksi test: setelah tag `t2-freeze`, ubah `PREDIKSI_TEST = True`, lalu **Run all**. Model dimuat dari Drive tanpa training ulang.

Hasil tersimpan di `MyDrive/UAS_DL/hasil/t2/`.

| Pengaturan | Nilai |
|---|---|
| Seed | 42 |
| Baseline | CLIP ViT-B/32 dan CLIP multilingual, tanpa training |
| Model utama | ConvNeXt-Tiny dan IndoBERT, semua lapisan dilatih |
| Perubahan terkontrol | Backbone ConvNeXt dibekukan |
| Metrik utama | nDCG@10 |

## Hasil

Diukur pada 25.000 kueri dan 15.000 produk validasi, Colab Tesla T4, seed 42. Sumber angka: `code/results/t2_*.json`.

| Model | nDCG@10 | Recall@10 | MRR@10 | Waktu training |
|---|---|---|---|---|
| CLIP tanpa training | 0,0111 | 0,0105 | 0,0255 | - |
| ConvNeXt dibekukan + IndoBERT | 0,6882 | 0,6464 | 0,8460 | 38,5 menit |
| ConvNeXt dilatih + IndoBERT | 0,9918 | 0,9029 | 0,9954 | 48,6 menit |

Model final adalah ConvNeXt dilatih + IndoBERT, dibekukan di tag `t2-freeze`.

## Prediksi test

`pencarian.csv` di tingkat teratas repo berisi 10 produk untuk masing-masing dari 25.000 kueri test. Berkas ini dibuat setelah tag `t2-freeze`, dengan bobot yang dimuat dari Drive tanpa training ulang.

Keluaran run itu disimpan di `t2_pencarian_test.ipynb`. Kodenya sama dengan `t2_pencarian.ipynb`, hanya `PREDIKSI_TEST` yang diubah menjadi `True`. Log training tetap ada di `t2_pencarian.ipynb`.

## Bobot model

Bobot disimpan di Google Drive, tidak di repo. Taruh berkasnya di `MyDrive/UAS_DL/hasil/t2/` dengan nama yang sama.

| Berkas | Isi | Ukuran |
|---|---|---|
| [`teks_best.pt`](https://drive.google.com/file/d/1Flf_qBGzjOepQRuGTyRPFu2cDDY5z_HN/view) | IndoBERT, dipakai kedua run | 249 MB |
| [`gambar_main_best.pt`](https://drive.google.com/file/d/1a6eZBapPO2UfgfNMP00teaeRnnIkrnqo/view) | ConvNeXt-Tiny model utama | 56 MB |
| [`gambar_ablation_best.pt`](https://drive.google.com/file/d/1VwwogSnfAcNRbBIIFFrLlGW1L2rmbzS9/view) | ConvNeXt-Tiny dengan backbone dibekukan | 56 MB |

## Perubahan dari rancangan awal

| Bagian | Rancangan awal | Yang dipakai |
|---|---|---|
| Cara mencocokkan | Satu embedding untuk teks dan gambar | Kueri dan gambar dibaca menjadi 5 atribut, lalu dicocokkan |
| Encoder gambar | Embedding CLIP dari cache, tidak dilatih | ConvNeXt-Tiny, semua lapisan dilatih |
| Encoder teks | Text encoder CLIP multilingual di-fine-tune | IndoBERT di-fine-tune |
| Loss | InfoNCE dengan negatif near miss | Log-loss per nilai atribut (teks) dan cross-entropy per atribut (gambar) |
| Perubahan terkontrol | Negatif near miss vs negatif acak | Backbone gambar dibekukan vs dilatih |

**Alasannya:**

- **Relevansi ternyata sama dengan kecocokan 5 atribut.** Pada 2.000 kueri train yang diperiksa, daftar produk relevan selalu sama persis dengan semua produk yang cocok di jenis, warna, motif, lengan, dan saku tempel. Jadi model bisa langsung mempelajari syaratnya, tanpa InfoNCE yang mempelajarinya secara tidak langsung.
- **Syarat pilihan dan penolakan bisa dibaca langsung.** Kueri seperti "marun atau cokelat" dan "hindari yang hijau" diterjemahkan menjadi daftar nilai yang diterima untuk setiap atribut.
- **Kesalahan bisa dilacak.** Setiap kegagalan terlihat asalnya, dari salah baca kueri atau salah baca gambar.
- **Detail kecil menentukan skor.** Kalau jenis, warna, dan motif benar semua tetapi lengan dan saku diabaikan, nDCG@10 hanya 0,6385.

InfoNCE tidak ikut dilatih sebagai pembanding, jadi hasil di atas tidak membuktikan bahwa InfoNCE lebih buruk. Pilihan ini didasarkan pada pemeriksaan data sebelum training.
