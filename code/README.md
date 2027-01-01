# UAS Deep Learning: katalog fashion

Mohamad Faisal Bashir (101032300036) dan Mohammad Fauzi Hadiwijaya (101032300044)

| Tugas | Yang dibuat | Metrik utama | Baseline | Model yang dibekukan | Kiriman |
|---|---|---|---|---|---|
| 1. Atribut gambar | ConvNeXt-Tiny, tiga kepala | Rata-rata macro-F1 | 0,7628 | **0,9871** | `atribut.csv` |
| 2. Pencarian produk | ConvNeXt-Tiny + IndoBERT | nDCG@10 | 0,0111 | **0,9918** | `pencarian.csv` |
| 3. Rekomendasi belanja | Transformer digabung aturan pola belanja | MAP@12 | 0,0027 | **0,1395** | `rekomendasi.csv` |

Semua skor diukur di data validasi. Sumber angka: `results/`.

## Isi folder

| Lokasi | Isi |
|---|---|
| `t1_atribut/` | Notebook Tugas 1, gambar, dan `color_check.py` |
| `t2_pencarian/` | `t2_pencarian.ipynb` (training) dan `t2_pencarian_test.ipynb` (keluaran prediksi test) |
| `t3_rekomendasi/` | Data dan baseline (`prepare_data.py`, `baseline.py`, `t3a_data.ipynb`), model (`t3b_model_main.ipynb`), dan eksperimen urutan acak (`t3b_model_ablation.ipynb`) |
| `common/` | Metrik MAP@12, Recall@12, hit rate@12, dan ujinya |
| `results/` | Skor setiap percobaan (`*.json`) dan tabel pendukung |
| `run_all.sh` | Menjalankan semuanya berurutan |
| `requirements.txt` | Daftar dependensi |

Setiap folder tugas punya README sendiri dengan penjelasan yang lebih rinci.

## Menyiapkan data

Dataset tidak ada di repo. Taruh ketiga ZIP dari pengajar dalam satu folder tanpa mengekstraknya:

```
UAS_DL/
├── DL1_Mahasiswa.zip    versi 2, 4,84 GB
├── DL2_Mahasiswa.zip    versi 2
└── DL3_Mahasiswa.zip
```

DL1 dan DL2 harus sama-sama versi 2.

## Urutan menjalankan

### Di Google Colab (cara yang kami pakai)

Taruh folder `UAS_DL` di `MyDrive`, pilih runtime T4 GPU, lalu **Run all** untuk setiap notebook dengan urutan ini:

| Urutan | Yang dijalankan | GPU | Perkiraan waktu |
|---|---|---|---|
| 1 | `t1_atribut/t1_atribut.ipynb` | T4 | 1 jam 45 menit |
| 2 | `t2_pencarian/t2_pencarian.ipynb` | T4 | 1 jam 30 menit |
| 3 | Notebook yang sama dengan `PREDIKSI_TEST = True`, setelah tag `t2-freeze` | T4 | 25 menit |
| 4 | `python -m t3_rekomendasi.prepare_data`, lalu `python -m t3_rekomendasi.baseline`, dari folder `code/` | Tidak perlu | 1 menit |
| 5 | `t3_rekomendasi/t3b_model_ablation.ipynb` | T4 | 20 menit |
| 6 | `t3_rekomendasi/t3b_model_main.ipynb` | T4 | 20 menit |
| 7 | `python -m t3_rekomendasi.prepare_data --test`, setelah tag `t3-freeze` | Tidak perlu | 1 menit |
| 8 | `t3b_model_main.ipynb` sekali lagi. Bobot dimuat, lalu `rekomendasi.csv` dibuat | T4 atau CPU | 40 menit di CPU, lebih cepat di T4 |

Ketiga tugas berdiri sendiri. Tugas 2 tidak memakai bobot atau hasil Tugas 1, dan sebaliknya.

### Di Linux dengan satu perintah

```bash
git clone <alamat repo> && cd <folder repo>
git fetch --tags                                  # tag t2-freeze dan t3-freeze diperlukan untuk prediksi test
pip install -r code/requirements.txt
UAS_DIR=/path/UAS_DL bash code/run_all.sh         # semua tugas
UAS_DIR=/path/UAS_DL bash code/run_all.sh t3      # satu tugas saja: t1, t2, atau t3
UAS_DIR=/path/UAS_DL SMOKE=1 bash code/run_all.sh t3    # uji cepat dengan data kecil, hanya t2 dan t3
```

Ketiga CSV disalin ke `UAS_DL/kiriman/`, diperiksa dengan `periksa.py`, lalu dibandingkan dengan CSV di repo. Siapkan sekitar 12 GB ruang kosong. Kalau training terputus, jalankan perintah yang sama lagi. Epoch yang sudah selesai tidak diulang.

## Lokasi bobot model

Bobot disimpan di Google Drive karena ukurannya besar.

| Tugas | Berkas | Isi | Ukuran | Folder tujuan |
|---|---|---|---|---|
| 1 | [`convnext_best.pt`](https://drive.google.com/file/d/15ROL7YUCUVtse21rjGFc3CVzZKitfsXg/view) | ConvNeXt-Tiny, model final | 56 MB | `UAS_DL/artifacts/t1/` |
| 2 | [`teks_best.pt`](https://drive.google.com/file/d/1Flf_qBGzjOepQRuGTyRPFu2cDDY5z_HN/view) | IndoBERT pembaca kueri | 249 MB | `UAS_DL/hasil/t2/` |
| 2 | [`gambar_main_best.pt`](https://drive.google.com/file/d/1a6eZBapPO2UfgfNMP00teaeRnnIkrnqo/view) | ConvNeXt-Tiny, model final | 56 MB | `UAS_DL/hasil/t2/` |
| 2 | [`gambar_ablation_best.pt`](https://drive.google.com/file/d/1VwwogSnfAcNRbBIIFFrLlGW1L2rmbzS9/view) | ConvNeXt-Tiny dengan backbone dibekukan | 56 MB | `UAS_DL/hasil/t2/` |
| 3 | [`main_best.pt`](https://drive.google.com/file/d/1UtdQzWBX1vvbH4rDv5SV_DrJmfBGDopR/view) | Transformer rekomendasi, porsi 10% di versi gabungan | 125 MB | `UAS_DL/hasil/t3b/` |

**Supaya training tidak diulang:**

- **Tugas 1:** taruh kelima berkas ini di `UAS_DL/artifacts/t1/`. Training dilewati karena `*_last.pt` sudah selesai, lalu notebook mencari tiga berkas lainnya.

  | Berkas | Cara menyediakan |
  |---|---|
  | [`convnext_main_last.pt`](https://drive.google.com/file/d/1fYb0Q6jED9kXdPDberwhiLN8mhZ0KxIU/view) | Unduh, 334 MB |
  | [`convnext_ablation_last.pt`](https://drive.google.com/file/d/1gtDpLpCAVsSxsGdKf1JyRGdr84BMNYAH/view) | Unduh, 334 MB |
  | `convnext_ablation_best.pt` | Salin `convnext_best.pt`, lalu ganti namanya. Isinya sama |
  | [`val_probs_main.npz`](https://drive.google.com/file/d/1DqE4twagDXexDyU7zF7JP7aumKpS1lXh/view) | Unduh, 2 MB |
  | [`val_probs_ablation.npz`](https://drive.google.com/file/d/1z7MsBIGTAnD40eWHLnTeCx3Lyd_bUx65/view) | Unduh, 2 MB |

- **Tugas 2 dan 3:** taruh bobot di atas beserta riwayat trainingnya di folder yang sama. Riwayatnya disalin dari `results/`:

| Dari | Menjadi |
|---|---|
| `results/t2_tables/t2_teks_history.json` | `UAS_DL/hasil/t2/teks_history.json` |
| `results/t2_tables/t2_main_history.json` | `UAS_DL/hasil/t2/gambar_main_history.json` |
| `results/t2_tables/t2_ablation_history.json` | `UAS_DL/hasil/t2/gambar_ablation_history.json` |
| `results/t3_tables/t3_main_history.json` | `UAS_DL/hasil/t3b/main_history.json` |

## Seed, GPU, dan durasi training

Seed semua percobaan: **42**. GPU semua training: **Tesla T4** di Google Colab gratis (2 vCPU). Python 3.13.18, PyTorch 2.14.1.

| Tugas | Percobaan | Durasi training | Skor validasi |
|---|---|---|---|
| 1 | Baseline: CLIP dibekukan + tiga lapisan linear | 10 detik, ditambah 757 detik membuat embedding | 0,7628 |
| 1 | ConvNeXt-Tiny, 4 epoch | 39,6 menit | 0,9870 |
| 1 | ConvNeXt-Tiny dengan loss berbobot kelas, 4 epoch (final) | 39,1 menit | 0,9871 |
| 2 | Baseline: CLIP multilingual | Tanpa training | 0,0111 |
| 2 | ConvNeXt dibekukan + IndoBERT | 38,5 menit | 0,6882 |
| 2 | ConvNeXt dilatih + IndoBERT (final) | 48,6 menit | 0,9918 |
| 3 | Baseline: 12 produk terpopuler | Tanpa training, 0,5 detik di CPU | 0,0027 |
| 3 | Transformer, urutan order diacak | 11,4 menit | 0,0544 |
| 3 | Transformer, urutan order asli | 11,4 menit | 0,1078 |
| 3 | Gabungan 10% Transformer dan 90% aturan (final) | Tanpa training tambahan | 0,1395 |

Durasi kedua model Tugas 2 sudah termasuk 10,8 menit melatih IndoBERT, yang dipakai bersama. Pada GPU, beberapa operasi tidak sepenuhnya deterministik, jadi training ulang bisa menghasilkan selisih kecil.

## Pembekuan model

| Tugas | Tanda pembekuan | Isi |
|---|---|---|
| 1 | SHA-256 bobot berawalan `f5c2b4d89def`, dicatat sebelum `test.csv` dibuka | ConvNeXt dengan loss berbobot kelas |
| 2 | Tag `t2-freeze` | ConvNeXt dilatih + IndoBERT |
| 3 | Tag `t3-freeze` | Gabungan dengan porsi model 0,1 |
