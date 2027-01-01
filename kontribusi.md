# Kontribusi anggota

| Anggota | NIM | Akun GitHub | Bagian |
|---|---|---|---|
| Mohamad Faisal Bashir | 101032300036 | `mohamadfaisalbashir` | Tugas 2, Tugas 3-B (model rekomendasi), berkas akhir repo |
| Mohammad Fauzi Hadiwijaya | 101032300044 | `fauziihadiwijaya` | Tugas 1, Tugas 3-A (data, metrik, dan baseline) |

Nomor PR dan commit di bawah merujuk ke repositori ini. Hampir semua PR digabung ke `main` oleh anggota yang bukan pembuatnya.

## Mohamad Faisal Bashir

| Pekerjaan | Bukti | Hasil |
|---|---|---|
| Tugas 2: data, baseline CLIP, pembaca kueri IndoBERT, encoder gambar ConvNeXt, eksperimen backbone dibekukan, dan analisis kesalahan | [PR #8](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/8) (`2f882da`, `b000cf1`, `26d0cc9`, `da95a24`), `results/t2_*.json` | nDCG@10 0,9918, dibanding 0,6882 dengan backbone dibekukan dan 0,0111 untuk baseline |
| Tugas 2: dokumentasi dan pembekuan model | [PR #9](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/9) (`dbd843c`), tag `t2-freeze` | README Tugas 2 |
| Tugas 2: prediksi test | [PR #14](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/14) (`38c1971`, `e7d5d24`) | `pencarian.csv`, 250.000 baris |
| Tugas 3-B: notebook model Transformer untuk run utama dan urutan acak | [PR #4](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/4) (`105eb3b`) | Notebook yang dipakai kedua run |
| Tugas 3-B: run utama dengan urutan asli | [PR #6](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/6) (`ff6f3f2`, `b000cca`, `bdda783`, `e04543f`), `results/t3_main.json` | MAP@12 0,1078 |
| Tugas 3-B: gabungan model dan aturan | [PR #9](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/9) (`9778e66`, `d253f87`, `ef582ea`), `results/t3_gabungan.json` | MAP@12 0,1395 |
| Tugas 3-B: pembekuan model dan prediksi test | [PR #12](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/12) (`5c20519`, `1d8767b`), tag `t3-freeze`, [PR #13](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/13) (`b3fafc6`, `552bb4a`) | `rekomendasi.csv`, 480.000 baris |
| README utama, `requirements.txt`, `run_all.sh`, dan laporan | [PR #16](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/16) | Berkas di `code/` dan `laporan.pdf` |

## Mohammad Fauzi Hadiwijaya

| Pekerjaan | Bukti | Hasil |
|---|---|---|
| Tugas 1: data, baseline CLIP linear, ConvNeXt-Tiny, dan eksperimen loss berbobot kelas | [PR #1](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/1) (`31430cd`), `results/t1_*.json` | Macro-F1 0,9871, dibanding 0,7628 untuk baseline |
| Tugas 1: run penuh, analisis pasangan warna yang tertukar, pembekuan model, dan prediksi test | [PR #3](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/3) (`28715ad`), [PR #10](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/10) (`7b38436`) | `atribut.csv`, 15.000 baris |
| Tugas 3-A: contoh training dari tiga cutoff semu, pencegahan kebocoran, metrik beserta ujinya, dan baseline populer | [PR #2](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/2) (`805884b`, `0ad2cd1`), `results/t3_baseline.json` | MAP@12 baseline 0,0027 |
| Tugas 3: run eksperimen urutan acak | [PR #5](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/5) (`efde655`), [PR #11](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/11) (`2a5be2e`), `results/t3_ablation.json` | MAP@12 0,0544 |
| Tugas 3: data kasus test setelah tag `t3-freeze` | `prepare_data.py --test` | 40.000 kasus, dipakai untuk `rekomendasi.csv` |

## Dikerjakan bersama

- Pembagian tugas.
- Keputusan memakai versi gabungan untuk prediksi test Tugas 3 ([PR #9](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/9) dan [PR #12](https://github.com/dl-uas-fauzi-faisal/Deep-Learning-Final-Exam-UAS-/pull/12)).
- Pemeriksaan pekerjaan satu sama lain lewat PR.

## Pemakaian AI

| Anggota | Alat | Dipakai untuk | Cara verifikasi |
|---|---|---|---|
| Fauzi | Claude (Anthropic) | Tugas 1: menulis kode dan penjelasan notebook, membaca hasil, menulis analisis kesalahan, dan menyusun draf laporan | Skor validasi dihitung ulang dari bobot yang dibekukan (0,9871), dan `atribut.csv` lolos `periksa.py`. Fauzi mencocokkan skor, melihat contoh gambar putih dan krem yang tertukar, dan membaca bagian Tugas 1 di laporan (halaman 2–6) |
| Fauzi | Claude (Anthropic) | Tugas 3-A: menyiapkan data, metrik, dan baseline (kode dan hasilnya), serta membuat `test_cases.parquet` setelah tag `t3-freeze` | 15 uji kode lolos, dan 600 contoh yang dibentuk ulang langsung dari data mentah dengan kode terpisah semuanya cocok |
| Fauzi | Claude (Anthropic) | Memeriksa PR sebelum digabung dan memandu langkah pengerjaan | Diperiksa dengan bantuan Claude: skor Tugas 3 dihitung ulang dari hasil per kasus dan sama dengan `results/t3_*.json`, `pencarian.csv` dan `rekomendasi.csv` lolos `periksa.py`, serta kode prediksi test sama dengan versi di tag `t2-freeze` dan `t3-freeze` kecuali sakelar `PREDIKSI_TEST` |
| Faisal | Claude (Anthropic) | Tugas 2 dan Tugas 3-B: membuat kode dan penjelasan notebook. Penentuan alur dan keputusan menjadi tanggung jawab Faisal | Diperiksa dengan bantuan Claude: skor validasi yang dihitung ulang dari bobot cocok dengan yang tersimpan (nDCG@10 0,9918 dan MAP@12 0,1078), serta `pencarian.csv` dan `rekomendasi.csv` lolos `periksa.py` |
| Faisal | Claude (Anthropic) | Menyusun laporan, README, `requirements.txt`, dan `run_all.sh` | Diperiksa dengan bantuan Claude: angka di laporan dan README dicocokkan dengan `results/` dan keluaran notebook. `run_all.sh` baru diuji untuk Tugas 3 dalam mode SMOKE |

Training Tugas 1 dan run urutan acak Tugas 3 dijalankan Fauzi di Google Colab. Commit `31430cd`, `28715ad`, `805884b`, dan `0ad2cd1` tercatat atas nama Claude karena pada waktu itu GitHub Fauzi mengalami error sehingga tidak bisa commit manual. Fauzi lalu mengizinkan Claude mengunggah commit tersebut. Setelah itu, Fauzi melakukan commit sendiri.
