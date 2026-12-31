# Konteks Bersama: UAS Deep Learning

Dokumen ini dibaca oleh semua anggota **dan AI yang mereka pakai** sebelum mulai bekerja. Tujuannya supaya keputusan, format file, dan pembagian kerja tetap sama.

Arti label:

- **[ATURAN]** dari soal ujian. Tidak boleh dilanggar.
- **[KEPUTUSAN]** kesepakatan kelompok. Boleh diubah, tapi lewat pull request ke file ini.
- **[CEK]** belum pasti. Periksa di data atau `PETUNJUK.md`, jangan ditebak.

---

## 1. Tim dan pembagian

| Peran | Nama | NIM | GitHub | Paket kerja |
|---|---|---|---|---|
| Anggota 1 | Mohamad Faisal Bashir | 101032300036 | `mohamadfaisalbashir` | T2, T3-B, R1 |
| Anggota 2 | Fauzi Hadiwijaya | 101032300044 | `fauziihadiwijaya` | T1, T3-A, R2 |

Kelompok ini hanya berdua, jadi pembagian di atas tetap.

| Paket | Isi | Beban GPU | Bergantung pada |
|---|---|---|---|
| T1 | Prediksi kategori, warna, pola dari gambar | Sedang | - |
| T2 | Pencarian produk dari teks | Sedang | Embedding gambar dari T1 |
| T3-A | Data, baseline, metrik, dan run eksperimen Tugas 3 | Sedang (1 run) | Kode model T3-B, hanya untuk run eksperimen |
| T3-B | Model utama Tugas 3 dan prediksi test | Berat | Data dari T3-A |
| R1 | Repo, `code/common`, perintah reproduksi | - | Semua paket |
| R2 | Penggabungan `laporan.pdf`, cek format CSV | - | Semua paket |

**[ATURAN] Deadline: Sabtu, 9 Januari 2027, 23.59 WIB.** Batas dua minggu yang masih tertulis di panduan dalam ZIP tidak berlaku lagi.

---

## 2. Aturan soal

- **[ATURAN]** Pakai data sintetis yang diberikan saja. Bobot pretrained boleh.
- **[ATURAN]** Tiap tugas harus melatih atau fine-tune neural network.
- **[ATURAN]** Pilih model dengan data validasi, bekukan, baru sentuh data test.
- **[ATURAN]** Metrik utama dipilih sebelum membandingkan model. Prosedur validasi sama untuk semua perbandingan.
- **[ATURAN]** Tiap tugas membandingkan baseline, model utama, dan **satu** perubahan terkontrol. Tabelnya memuat skor, waktu training, dan hardware.
- **[ATURAN]** Kalau data training disampel, tulis ukuran dan metode sampelnya.
- **[ATURAN]** Jangan berbagi kode, laporan, atau hasil dengan kelompok lain.
- **[ATURAN]** Pemakaian AI wajib dicatat: nama alat, dipakai untuk apa, cara memverifikasi hasilnya.
- **[ATURAN]** Dataset tidak masuk GitHub. File di atas 100 MB cukup ditautkan.

**Bobot nilai:** 3 tugas × 30 poin, reproduksibilitas 5, kontribusi individu 5.

| Komponen per tugas | Poin |
|---|---|
| Persiapan data | 4 |
| Desain model dan training | 7 |
| Eksperimen | 6 |
| Pemilihan metrik (2 pemilihan dan perhitungan, 2 alasan, 1 keterbatasan) | 5 |
| Hidden test | 5 |
| Analisis error | 3 |

Hidden test hanya 5 dari 30 poin. Utamakan eksperimen yang rapi dan penjelasan yang jelas, bukan model besar.

---

## 3. Data

Ekstrak ketiga ZIP bersebelahan di satu folder (`DATA_ROOT`). ZIP bernomor di `DL1_Mahasiswa/gambar` dibiarkan utuh.

| Paket | Isi | Ukuran |
|---|---|---|
| `DL1_Mahasiswa` | 150.000 gambar 512 × 512: 120.000 train, 15.000 validasi, 15.000 test | 4,84 GB |
| `DL2_Mahasiswa` | Kueri: 450.000 train, 25.000 validasi, 25.000 test. Gambarnya dari DL1 | 103,32 MB |
| `DL3_Mahasiswa` | 21.912.993 baris dari 12.315.069 order, 20 file Parquet | 329,71 MB |

**Siapa memakai dataset apa**

| Dataset | Anggota 1 (Faisal) | Anggota 2 |
|---|---|---|
| DL1 | Ya, untuk gambar galeri dan training T2 | Ya, utama untuk T1 |
| DL2 | Ya, utama untuk T2 | Tidak perlu |
| DL3 | Hasil olahan T3-A untuk T3-B. Data mentah hanya untuk uji `run_all.sh` | Ya, utama untuk T3-A |

Kedua anggota harus memakai versi unduhan yang sama, yaitu yang ukurannya seperti di tabel atas.

**Hasil pengecekan data (30 Desember)**

- DL1: 150.000 gambar 512 × 512, tidak ada ID ganda antarsplit. Label validasi lengkap. Di train, warna kosong 10.281 dan motif kosong 10.135.
- DL2: galeri train, validasi, dan test sama dengan split DL1 yang bernama sama. Satu produk punya satu gambar. Tidak ada kueri validasi tanpa produk relevan.
- DL3: `kandidat.csv` dan `kandidat_test.csv` isinya sama, 120.000 produk. ID-nya sama dengan galeri train DL2.
- DL1 dan DL2 yang dipakai adalah versi 2. Keduanya harus dipakai bersama.

---

## 4. Struktur repo

**[ATURAN]** Tingkat teratas branch `main` hanya berisi enam item: `laporan.pdf`, `code/`, `kontribusi.md`, `atribut.csv`, `pencarian.csv`, `rekomendasi.csv`. File konteks AI, termasuk dokumen ini, disimpan di `code/docs/`.

```text
code/
  README.md            versi paket, path data, seed, satu perintah reproduksi
  requirements.txt
  config.yaml          DATA_ROOT, ARTIFACT_ROOT, seed
  run_all.sh           membuat ulang tabel laporan dan 3 CSV
  docs/KONTEKS_UAS_DL.md
  common/              seed.py, metrics.py, io.py
  t1_atribut/
  t2_pencarian/
  t3_rekomendasi/
  results/             satu JSON per run
```

Bobot dan cache disimpan di `ARTIFACT_ROOT`, di luar repo.

**Alur Git**

- **[ATURAN]** Tiap anggota bekerja di fork, membuka pull request ke repo kelompok, lalu menyinkronkan fork setelah merge.
- **[KEPUTUSAN]** Repo kelompok dibuat di GitHub Organization supaya semua anggota bisa melakukan fork. Kalau repo private, izinkan fork repo private di pengaturan organisasi dan beri akses ke dosen.
- **[KEPUTUSAN]** Nama branch: `t1/...`, `t2/...`, `t3a/...`, `t3b/...`, `r/...`. Setiap PR direview anggota lain sebelum merge.

---

## 5. Kontrak antarpaket

Jangan ubah format di bagian ini tanpa memberi tahu anggota lain. Seed bersama: `42`.

### Dari T1 ke T2

| File di `ARTIFACT_ROOT/t1/` | Isi |
|---|---|
| `emb_clip_b32_{split}.npy` | `float16`, bentuk `[N, 512]`, embedding gambar CLIP ViT-B/32 setelah proyeksi, sudah dinormalisasi L2 |
| `emb_clip_b32_{split}_ids.csv` | Kolom `row,image_id`, urutannya sama dengan baris `.npy` |
| `convnext_main_best.pt` | Bobot model utama T1, titik awal encoder gambar T2 |

Split test baru diekstrak setelah model dibekukan.

### Dari T3-A ke T3-B

| File di `ARTIFACT_ROOT/t3/` | Isi |
|---|---|
| `product_index.csv` | `product_idx,product_id`. Indeks 0 untuk padding |
| `train_examples.parquet` | Satu baris = satu contoh: riwayat sebelum order ke-t, target isi order ke-t |
| `train_examples_dev.parquet` | 100.000 contoh dengan skema yang sama, untuk mulai lebih awal |
| `val_cases.parquet` | 40.000 kasus validasi, riwayat sampai 31 Oktober 2025 |
| `test_cases.parquet` | 40.000 kasus test. Baru dibuat **setelah** model dibekukan |

Skema contoh dan kasus:

| Kolom | Tipe | Arti |
|---|---|---|
| `case_id` | string | Hanya untuk validasi dan test |
| `customer_id` | string | |
| `items` | list<int32> | `product_idx` riwayat, dari order terlama ke terbaru |
| `order_idx` | list<int32> | Nomor order tiap item. Item dalam satu order bernomor sama |
| `n_prior_orders` | int32 | Jumlah order sebelumnya, dihitung sebelum riwayat dipotong |
| `target` | list<int32> | Hanya untuk training |

### Hasil setiap run

Simpan ke `code/results/{tugas}_{run}.json`. Tabel laporan dibuat dari file ini, bukan diketik manual.

```json
{
  "task": "t1", "run": "main", "metric_primary": "macro_f1_mean",
  "scores": {}, "expected_effect": "ditulis sebelum run", "observed_effect": "",
  "train_seconds": 0, "hardware": "", "seed": 42,
  "n_train": 0, "sampling": "", "pretrained": "", "commit": ""
}
```

`run` diisi `baseline`, `main`, atau `ablation`.

---

## 6. Paket T1: atribut gambar

**Penanggung jawab:** Anggota 2

**Aturan**

- **[ATURAN]** Prediksi hanya dari piksel. `image_id` tidak boleh jadi fitur. Tidak boleh memakai data DL2.
- **[ATURAN]** Label persis seperti `label.csv`: 12 kategori, 16 warna, 8 pola. Warna latar diabaikan.
- **[ATURAN]** Label warna atau pola yang kosong dilewati di loss, tapi label lain dari gambar itu tetap dipakai.

**Keputusan**

| Bagian | Pilihan |
|---|---|
| Praproses | Salinan gambar 256 px disimpan ke cache, input model 224 px |
| Baseline | CLIP ViT-B/32 dibekukan, tiga head linear |
| Model utama | ConvNeXt-Tiny pretrained, fine-tune penuh, tiga head, 3–5 epoch |
| Perubahan terkontrol | Cross-entropy biasa vs berbobot kelas. Hal lain sama |
| Metrik utama | Rata-rata macro-F1 dari kategori, warna, dan pola |
| Metrik pembanding | Akurasi per atribut, akurasi ketiganya benar sekaligus |
| Augmentasi | Crop ringan dan flip horizontal. Tanpa hue atau color jitter kuat karena merusak label warna |

Flip horizontal hanya dipakai kalau tidak ada pola yang artinya berubah saat dibalik **[CEK]**.

**Langkah**

1. Hitung frekuensi label dan jumlah label kosong.
2. Buat cache gambar dan embedding CLIP. Serahkan embedding ke T2 secepatnya.
3. Latih baseline, model utama, lalu eksperimen.
4. Bekukan model, beri tag `t1-freeze`, prediksi test, buat `atribut.csv`.

**Wajib dijawab di laporan**

- Bagaimana label langka ditangani, dan layer mana yang dilatih atau dibekukan?
- Skor per atribut. Bagaimana metrik memperlakukan pola langka dibanding pola umum?
- Dua label yang sering tertukar, dengan contoh gambar validasi dan detail visual penyebabnya.

---

## 7. Paket T2: pencarian produk

**Penanggung jawab:** Anggota 1 (Faisal)

**Aturan**

- **[ATURAN]** Saat prediksi hanya boleh memakai teks kueri dan gambar galeri. Label atau deskripsi produk galeri tidak boleh dipakai.
- **[ATURAN]** `deskripsi_train.csv` dan bobot yang dilatih dari DL1 boleh dipakai untuk training.
- **[ATURAN]** Cari hanya di galeri yang sesuai. Validasi dan test masing-masing punya 15.000 produk.
- **[ATURAN]** Produk cocok harus memenuhi semua syarat yang disebut. "Merah atau hitam" berarti salah satu cukup. Detail yang tidak disebut diabaikan.
- **[ATURAN]** `product_ids` di `relevansi_*.parquet` tidak punya urutan.
- **[ATURAN]** Selalu keluarkan 10 produk berbeda per kueri, walaupun yang cocok kurang dari 10.

**Keputusan**

| Bagian | Pilihan |
|---|---|
| Baseline | Embedding gambar CLIP ViT-B/32 dari T1 dan text encoder `sentence-transformers/clip-ViT-B-32-multilingual-v1`, tanpa fine-tune |
| Encoder gambar | ConvNeXt-Tiny, dimulai dari bobot T1, dengan 5 kepala terpisah: jenis, warna, motif, lengan, saku tempel |
| Encoder teks | IndoBERT (`indobenchmark/indobert-base-p1`), di-fine-tune untuk membaca nilai atribut apa saja yang diterima kueri |
| Label training | Atribut gambar dari `deskripsi_train.csv`. Target kueri diturunkan dari daftar relevansi train |
| Skor produk | Peluang produk memenuhi semua syarat kueri sekaligus, yaitu jumlah log peluang di 5 atribut |
| Perubahan terkontrol | Encoder gambar dibekukan vs dilatih. Hal lain sama |
| Metrik utama | nDCG@10 biner, pembagi ideal memakai min(jumlah relevan, 10) |
| Metrik pembanding | Recall@10, MRR@10 |

**Status (31 Desember):** notebook `t2_pencarian.ipynb` selesai ditulis dan alurnya sudah diuji di CPU dengan gambar dan bobot tiruan. Run penuh di Colab belum dijalankan, jadi belum ada skor T2. Notebook masuk repo lewat PR setelah run selesai.

**Yang dibutuhkan notebook dari folder `t1`:** `convnext_main_best.pt`, `emb_clip_b32_validation.npy`, dan `emb_clip_b32_validation_ids.csv`. Setelah tag `t2-freeze`, tidak ada berkas T1 lain yang diperlukan.

**Kenapa rancangan ini**

- Relevansi terbukti sama dengan kecocokan 5 atribut pada 6.000 kueri train yang diuji. Mengabaikan lengan dan saku membatasi nDCG@10 validasi di sekitar 0,64, walaupun jenis, warna, dan motif benar semua.
- ConvNeXt-Tiny di T1 mencapai macro-F1 validasi 0,996 (jenis), 0,969 (warna), dan 0,996 (motif), sekitar 10 menit per epoch di T4.
- Kalimat validasi dan test berbeda dari train. Model teks kecil yang dilatih dari nol hanya membaca tepat 14–21% kueri berisi kata baru "hindari", jadi dipakai model yang sudah mengenal bahasa Indonesia.

**Syarat dan penjagaan**

- IndoBERT belum diuji. Kalau ketepatan membaca jenis, warna, dan motif di validasi di bawah 95%, bandingkan dengan DistilBERT multilingual. Lengan dan saku diukur di 5.000 kueri train yang disisihkan.
- Kueri training hanya yang punya minimal 10 produk relevan (sekitar 95%), diambil 150.000 secara acak. Pada kueri dengan sedikit produk relevan, target yang diturunkan dari daftar relevansi bisa salah.
- Selama training model teks, 30% kata di luar istilah produk ditutup acak supaya model tidak menghafal susunan kalimat train.
- Lengan dan saku tidak punya label validasi. Sisihkan 5.000 gambar train untuk mengukurnya.
- 16% kueri validasi menyentuh kombinasi jenis, warna, dan motif yang tidak ada di train. Laporkan skornya terpisah.
- Bobot T1 boleh dipakai di T2. **Bobot T2 tidak boleh dipakai di T1**, karena T2 belajar dari deskripsi DL2.

**Contoh hitungan nDCG@10**

| Situasi | Skor |
|---|---|
| 2 relevan, muncul di peringkat 1 dan 2 | 1,000 |
| 2 relevan, hanya satu ditemukan, di peringkat 1 | 0,613 |
| 2 relevan, hanya satu ditemukan, di peringkat 10 | 0,177 |
| 2 relevan, satu tetap di peringkat 2, satu turun dari 1 ke 10 | 0,564 |

**Langkah**

1. Uji seluruh alur dengan mode SMOKE.
2. Jalankan baseline, lalu ukur ketepatan IndoBERT di validasi.
3. Latih model utama, lalu eksperimen encoder gambar dibekukan.
4. Bekukan model, beri tag `t2-freeze`, prediksi test, buat `pencarian.csv`.

**Wajib dijawab di laporan**

- Bagaimana metrik menilai kueri yang hanya punya dua produk relevan?
- Apa yang terjadi kalau item relevan turun dari peringkat 1 ke 10?
- Dua kueri validasi yang berbeda satu detail, lima gambar teratas masing-masing, dan penjelasan perbedaannya.

---

## 8. Paket T3: rekomendasi belanja

**Aturan untuk T3-A dan T3-B**

- **[ATURAN]** Urutkan 12 produk untuk order pertama setelah cutoff. Produk yang pernah dibeli **boleh** direkomendasikan lagi, jadi jangan difilter.
- **[ATURAN]** Produk dalam satu order tidak punya urutan.
- **[ATURAN]** Data training: 1 Januari 2024 sampai 31 Oktober 2025. Order lebih awal dipakai untuk memprediksi keranjang berikutnya.
- **[ATURAN]** Validasi: 40.000 kasus per 1 November 2025. `target_validation.csv` hanya untuk mengecek prediksi.
- **[ATURAN]** Test: 40.000 kasus per 1 Desember 2025. `riwayat_tambahan_test.parquet` baru ditambahkan setelah model dibekukan. Pelanggan yang hanya punya riwayat November tetap harus diprediksi.
- **[ATURAN]** Kandidat 120.000 produk, sama untuk validasi dan test.

**Keputusan bersama**

| Bagian | Pilihan |
|---|---|
| Baseline | 12 produk training terpopuler, sama untuk semua pelanggan |
| Model utama | Transformer sekuensial kecil (gaya SASRec, 2 layer, dimensi 128). Satu token = satu order, yaitu rata-rata embedding item di order itu |
| Jalur beli ulang | Bonus skor yang dipelajari untuk barang riwayat, menurut umur order dan frekuensi |
| Contoh training | 1.931.922 contoh dari cutoff semu 1 Agustus, 1 September, dan 1 Oktober 2025 |
| Epoch | Maksimal 10, berhenti kalau MAP@12 validasi tidak naik 2 epoch berturut-turut |
| Panjang riwayat | Maksimal 20 order terakhir |
| Loss | Sampled softmax |
| Perubahan terkontrol | Urutan order asli vs diacak |
| Metrik utama | MAP@12 |
| Metrik pembanding | Recall@12, hit rate@12 |
| Tanpa riwayat | Pakai 12 produk terpopuler |

**Supaya eksperimen urutan adil:** potong riwayat ke 20 order terakhir dulu, baru acak. Dengan begitu kedua model melihat produk yang sama. Pengacakan memakai seed tetap dan berlaku di training dan validasi. Prediksi hanya order target di akhir riwayat. Jangan memprediksi di setiap posisi, karena pada riwayat yang diacak, order masa depan bisa bocor.

**Pembanding di 40.000 kasus validasi**

| Cara | MAP@12 |
|---|---|
| 12 produk terpopuler (baseline resmi) | 0,0027 |
| Beli lagi + populer 30 hari | 0,0923 |
| Beli ulang + pola barang A ke B, tanpa training | 0,1386 |

Peluang beli ulang 7,9% untuk barang di order terakhir, 4,0% di order sebelumnya, lalu di bawah 0,5%. Karena itu skor run urutan acak diduga turun cukup jauh.

**Notebook:** `t3b_model_main.ipynb` (Faisal, urutan asli) dan `t3b_model_ablation.ipynb` (Fauzi, urutan diacak). Isinya sama kecuali baris `RUN`. `CFG` dikunci sejak 30 Desember karena run acak sudah berjalan. Kalau harus berubah, kedua run diulang. Keduanya memakai T4.

**Hasil di 40.000 kasus validasi (31 Desember)**

| Cara | Semua | Satu order | Lebih dari satu |
|---|---|---|---|
| 12 produk terpopuler (baseline) | 0,0027 | 0,0024 | 0,0027 |
| Transformer, urutan diacak | 0,0544 | 0,0866 | 0,0511 |
| **Transformer, urutan asli (model utama)** | **0,1078** | **0,1019** | **0,1084** |

- Model utama juga mencapai Recall@12 0,2328 dan hit rate@12 0,3339. Kedua run memakai T4, sekitar 11,4 menit, dan bobot terbaiknya dari epoch 3.
- Selisih urutan asli dan acak 0,0534 (rentang 95%: 0,0514 sampai 0,0553). Selisihnya kecil untuk pelanggan satu order (0,0153) dan besar untuk yang lebih dari satu (0,0573), sesuai dugaan.
- Aturan beli ulang + pola A ke B tanpa training (0,1386) masih di atas model utama. Ini harus ditulis jujur di laporan. Model kalah terutama di kasus beli ulang.
- **[KEPUTUSAN]** Model utama tidak diubah lagi. Bobot dari run 31 Desember yang dibekukan dan dipakai untuk prediksi test.

**Sisa langkah Tugas 3**

1. Fauzi me-review dan merge PR #6 (hasil run utama).
2. Tag `t3-freeze` dibuat di `main`.
3. Fauzi membuat `test_cases.parquet` dari `riwayat_tambahan_test.parquet`, lalu menaruhnya di folder Drive bersama. Berkas ini tidak masuk GitHub.
4. Faisal menjalankan ulang `t3b_model_main.ipynb`. Model dimuat dari Drive tanpa training, lalu `rekomendasi.csv` dibuat dan diperiksa dengan `periksa.py`.
5. PR berisi `rekomendasi.csv` dan notebook versi akhir.

**Contoh hitungan MAP@12, keranjang berisi 3 produk, 2 ditemukan**

| Posisi temuan | Skor |
|---|---|
| Peringkat 1 dan 2 | 0,667 |
| Peringkat 1 dan 12 | 0,389 |
| Peringkat 11 dan 12 | 0,086 |

Pembelian ulang dihitung sama seperti pembelian baru. Produk yang sama dalam satu keranjang target dihitung sekali.

### T3-A: data dan evaluasi

**Penanggung jawab:** Anggota 2

1. Baca 20 file Parquet satu per satu, kelompokkan per `customer_id` dan `order_id`, urutkan menurut waktu.
2. Buat `train_examples_dev.parquet` lebih dulu, serahkan ke T3-B, lalu buat versi penuh.
3. Tulis fungsi metrik di `code/common/metrics.py` dan jalankan baseline.
4. Jalankan eksperimen urutan acak dengan kode T3-B. Jenis GPU, sampel, dan seed harus sama.
5. Hitung skor terpisah untuk pelanggan dengan satu order sebelumnya dan yang lebih dari satu.
6. Setelah `t3-freeze`, buat `test_cases.parquet`.

### T3-B: model dan prediksi

**Penanggung jawab:** Anggota 1 (Faisal)

1. Bangun model dan jalankan dengan data dev sampai seluruh alur berjalan.
2. Latih model utama dengan sampel penuh. Catat waktu dan hardware.
3. Beri skor ke 120.000 kandidat per kasus secara batch.
4. Bekukan model, beri tag `t3-freeze`, prediksi test, buat `rekomendasi.csv`.

**Wajib dijawab di laporan**

- Bagaimana metrik menilai model yang menemukan dua dari tiga produk? (T3-A)
- Bagaimana metrik memperlakukan pembelian ulang? (T3-A)
- Skor pelanggan satu order vs lebih dari satu order. (T3-A)
- Apakah urutan pembelian berpengaruh? (T3-B)
- Satu pembelian yang terlewat oleh model dan kemungkinan penyebabnya. (T3-B)

---

## 9. Paket R: reproduksi, laporan, pengumpulan

**R1, Anggota 1 (Faisal)**

- Buat repo, `config.yaml`, dan `code/common`.
- `run_all.sh` membuat ulang tabel laporan dan ketiga CSV. Sediakan dua mode: memakai bobot tersimpan dan melatih ulang.
- Uji di lingkungan bersih.

**R2, Anggota 2**

- Gabungkan laporan. **[ATURAN]** Maksimal 18 halaman, memuat nama dan NIM semua anggota.
- Jalankan `python periksa.py <path CSV>` dari folder dataset masing-masing.
- Pastikan dosen bisa membuka repo, file tertaut, dan pull request.

Tiap anggota menulis bagian laporan untuk paketnya sendiri.

| Bagian laporan | Halaman **[KEPUTUSAN]** |
|---|---|
| Identitas dan ringkasan | 1 |
| Tugas 1, 2, 3 | 5 per tugas |
| Reproduksi, pemakaian AI, referensi | 2 |

Setiap tugas juga harus memuat: cara menghitung metrik, efek yang diharapkan vs yang terjadi, satu contoh validasi yang menunjukkan kelemahan metrik, dan apakah metrik lain akan mengubah pilihan model.

### Format CSV

**[ATURAN]** UTF-8, koma, satu baris header, tanpa kolom indeks. ID persis seperti template. Tidak ada produk berulang dalam satu ranking.

| File | Template | Header | Jumlah baris |
|---|---|---|---|
| `atribut.csv` | `template_atribut.csv` | `image_id,category,color,pattern` | 15.000 |
| `pencarian.csv` | `template_pencarian.csv` | `query_id,rank,product_id` | 250.000 (rank 1–10) |
| `rekomendasi.csv` | `template_rekomendasi.csv` | `case_id,rank,product_id` | 480.000 (rank 1–12) |

---

## 10. Jadwal

| Tanggal | Faisal | Fauzi |
|---|---|---|
| Rab 30 Des | T3-B: notebook selesai, mulai run `main` | T1 dan T3-A selesai, run urutan acak berjalan |
| Kam 31 Des | T3-B: skor `main` selesai, PR #6 terkirim. T2: notebook selesai ditulis | T3-A: skor urutan acak selesai. Review PR #6 |
| Jum 1 Jan | T3-B: `rekomendasi.csv`. T2: SMOKE, lalu run penuh | T3-A: data test setelah tag `t3-freeze` |
| Sab 2 Jan | T2: baseline dan model utama | Tulisan T1 |
| Min 3 Jan | T2: eksperimen, freeze, `pencarian.csv` | Tulisan T3-A |
| Sen 4 Jan | T2: analisis kesalahan | Cek format tiga CSV |
| Sel 5 – Rab 6 Jan | Tulisan T2 dan T3-B | Gabungkan laporan |
| Kam 7 Jan | `code/README.md`, `run_all.sh`, `kontribusi.md` | Laporan draf penuh |
| Jum 8 Jan | Uji di lingkungan bersih | `periksa.py`, cek tautan dan akses dosen |
| Sab 9 Jan | Cadangan, kumpulkan sebelum 23.59 WIB | Cadangan, kumpulkan sebelum 23.59 WIB |

Kalau waktu mepet, kurangi ukuran sampel Tugas 3 dan jumlah epoch. Jangan menghapus eksperimen pembanding atau analisis error.

---

## 11. Aturan untuk AI

1. Baca dokumen ini dulu. Tanyakan paket mana yang sedang dikerjakan kalau pengguna belum menyebutnya.
2. Kerjakan hanya folder paket itu. Perubahan di `code/common` atau bagian 5 harus disetujui anggota lain.
3. Jangan mengarang nama kolom, skor, waktu training, atau sitasi. Kalau belum ada datanya, tulis `[ISI]`.
4. Jangan memakai data test untuk memilih model, mengatur parameter, atau memperbaiki kode sebelum ada tag freeze.
5. Dalam satu eksperimen, ubah satu hal saja.
6. Tulis `expected_effect` sebelum eksperimen dijalankan.
7. Kalau saran AI bertentangan dengan **[ATURAN]**, ikuti aturan dan beri tahu pengguna.
8. Penjelasan dan laporan dalam bahasa Indonesia. Nama variabel dan fungsi dalam bahasa Inggris.
9. Di akhir sesi, buat ringkasan: yang selesai, file yang berubah, keputusan baru, dan langkah berikutnya. Sertakan satu baris untuk catatan pemakaian AI.

### Prompt pembuka

Lampirkan dokumen ini, lalu kirim:

> Baca KONTEKS_UAS_DL.md. Saya Anggota `[1/2]` dan sedang mengerjakan paket `[T1/T2/T3-A/T3-B/R]`, langkah `[nomor]`. Ikuti semua [ATURAN] dan format di bagian 5. Sebelum menulis kode, sebutkan [CEK] yang harus saya periksa di data dan tanyakan kalau ada yang belum jelas.

---

## 12. Catatan pemakaian AI

Salin ke `kontribusi.md` saat pengumpulan.

| Tanggal | Anggota | Alat | Dipakai untuk | Cara verifikasi |
|---|---|---|---|---|
| 29-12-2026 | Faisal | Claude | Menyusun draf pembagian tugas dan dokumen konteks ini | `[ISI setelah dicocokkan dengan soal]` |
| 30-12-2026 | Faisal | Claude | Analisis data DL2 dan DL3, perbandingan kandidat model, dan penulisan kode notebook T3-B | Uji SMOKE di CPU untuk kedua run, overfit satu batch, `periksa.py` dengan data tiruan. Run penuh dijalankan Faisal dan Fauzi di Colab T4, lalu skornya dicocokkan dengan berkas JSON |
| 31-12-2026 | Faisal | Claude | Penulisan kode notebook T2 dan analisis hasil T3 | Semua sel dijalankan di CPU dengan gambar dan bobot tiruan, training diputus lalu disambung, `periksa.py`. Run penuh: `[ISI]` |

## 13. Perubahan keputusan

| Tanggal | Yang berubah | Alasan | Disetujui oleh |
|---|---|---|---|
| 30-12-2026 | Deadline jadi 9 Januari 2027, jadwal dipadatkan, ukuran DL1 dan DL2 diperbarui | Pengumuman terbaru di lembar soal | `[ISI]` |
| 30-12-2026 | T2: dari CLIP + InfoNCE menjadi ConvNeXt-Tiny + IndoBERT yang mencocokkan 5 atribut | Relevansi terbukti sama dengan kecocokan 5 atribut, dan hasil T1 mendukung ConvNeXt | Faisal. Fauzi: `[ISI]` |
| 30-12-2026 | T3: ditambah jalur beli ulang, `CFG` dikunci | Beli ulang dan pola barang A ke B adalah sinyal terkuat | Faisal. Fauzi: `[ISI]` |
| 30-12-2026 | T3-B dikerjakan lebih dulu daripada T2 | Run urutan acak menunggu kode T3-B | Faisal |
| 31-12-2026 | Model utama T3 dibekukan apa adanya, tanpa putaran perbaikan | Kalau `CFG` berubah, run urutan acak harus diulang juga | Faisal |
