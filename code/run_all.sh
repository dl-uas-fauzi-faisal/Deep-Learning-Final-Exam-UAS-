#!/usr/bin/env bash
# Menjalankan ulang ketiga tugas dari data mentah sampai tiga CSV kiriman.
#
#   bash run_all.sh            semua tugas
#   bash run_all.sh t1         satu tugas saja: t1, t2, atau t3
#   SMOKE=1 bash run_all.sh t3 uji cepat dengan data kecil (hanya t2 dan t3)
#
# Pengaturan lewat variabel lingkungan:
#   UAS_DIR    folder berisi DL1_Mahasiswa.zip, DL2_Mahasiswa.zip, dan DL3_Mahasiswa.zip.
#              Bobot dan hasil juga disimpan di sini.             (bawaan: ./UAS_DL)
#   LOCAL_DIR  disk cepat untuk data hasil ekstrak, minimal 12 GB (bawaan: $UAS_DIR/data)
#
# Bobot yang sudah ada di UAS_DIR dimuat, tidak dilatih ulang. Lokasi bobot ada di README.md.
set -euo pipefail

TUGAS="${1:-semua}"
case "$TUGAS" in semua|t1|t2|t3) ;; *) echo "Pilihan: semua, t1, t2, atau t3"; exit 1 ;; esac

KODE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
UAS_DIR="${UAS_DIR:-$PWD/UAS_DL}"
[ -d "$UAS_DIR" ] || { echo "Folder data tidak ada: $UAS_DIR. Atur dengan UAS_DIR=/path/UAS_DL"; exit 1; }
UAS_DIR="$(cd "$UAS_DIR" && pwd)"
LOCAL_DIR="${LOCAL_DIR:-$UAS_DIR/data}"; mkdir -p "$LOCAL_DIR"; LOCAL_DIR="$(cd "$LOCAL_DIR" && pwd)"
SMOKE="${SMOKE:-0}"
CATATAN="$UAS_DIR/notebook_dijalankan"; KIRIMAN="$UAS_DIR/kiriman"; mkdir -p "$CATATAN" "$KIRIMAN"

# Nama variabel yang dibaca notebook dan modul Python
export DATA_ROOT="$LOCAL_DIR" ARTIFACT_ROOT="$UAS_DIR/artifacts" DRIVE_DIR="$UAS_DIR" LOCAL_DIR SMOKE
export PYTHONPATH="$KODE${PYTHONPATH:+:$PYTHONPATH}"

judul() { printf '\n=== %s | %s\n' "$(date +%H:%M:%S)" "$1"; }
butuh() { [ -f "$UAS_DIR/$1" ] || { echo "Berkas belum ada: $UAS_DIR/$1"; exit 1; }; }
tag_ada() {
  [ "$(git -C "$KODE" tag -l "$1")" = "$1" ] || {
    echo "Tag $1 tidak ditemukan. Jalankan: git fetch --tags. Data test hanya dibuka setelah model dibekukan."; exit 1; }
}
notebook() {   # notebook <berkas .ipynb> <nama hasil>
  jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 \
    --output-dir "$CATATAN" --output "$2" "$KODE/$1"
}
ekstrak_dl3() {   # ekstrak_dl3 latih | test
  python - "$UAS_DIR/DL3_Mahasiswa.zip" "$LOCAL_DIR/DL3_Mahasiswa" "$1" <<'PY'
import shutil, sys, zipfile
from pathlib import Path
sumber, tujuan, bagian = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
with zipfile.ZipFile(sumber) as z:
    isi  = [n for n in z.namelist() if not n.endswith('/')]
    akar = next(n for n in isi if n.endswith('kandidat.csv'))[:-len('kandidat.csv')]
    for n in isi:
        rahasia = 'riwayat_tambahan_test' in n          # baru dibuka setelah tag t3-freeze
        if not n.startswith(akar) or rahasia != (bagian == 'test'): continue
        t = tujuan / n[len(akar):]
        if t.exists() and t.stat().st_size == z.getinfo(n).file_size: continue
        t.parent.mkdir(parents=True, exist_ok=True)
        with z.open(n) as a, open(t, 'wb') as b: shutil.copyfileobj(a, b, 1 << 20)
PY
}
kirim() {   # kirim <csv hasil> <folder data yang memuat periksa.py>
  local nama; nama="$(basename "$1")"
  cp "$1" "$KIRIMAN/$nama"
  (cd "$2" && python periksa.py "$KIRIMAN/$nama")
  if [ -f "$KODE/../$nama" ]; then
    if cmp -s "$KIRIMAN/$nama" "$KODE/../$nama"; then echo "$nama sama persis dengan yang ada di repo"
    else echo "$nama berbeda dari yang ada di repo (wajar kalau model dilatih ulang)"; fi
  fi
}

tugas1() {
  judul "Tugas 1: atribut gambar"
  [ "$SMOKE" = 1 ] && { echo "Tugas 1 tidak punya mode SMOKE, dilewati"; return; }
  butuh DL1_Mahasiswa.zip
  [ -e "$LOCAL_DIR/DL1_Mahasiswa.zip" ] || ln -s "$UAS_DIR/DL1_Mahasiswa.zip" "$LOCAL_DIR/DL1_Mahasiswa.zip"
  notebook t1_atribut/t1_atribut.ipynb t1_atribut.ipynb      # pembekuan bobot dicatat di artifacts/t1/freeze.json
  kirim "$ARTIFACT_ROOT/t1/atribut.csv" "$LOCAL_DIR/DL1_Mahasiswa"
  # nilai b* putih, krem, hitam, dan navy (Tabel 6 di laporan)
  python "$KODE/t1_atribut/color_check.py" "$LOCAL_DIR/DL1_Mahasiswa" "$ARTIFACT_ROOT/t1/color_overlap.png" | tee "$ARTIFACT_ROOT/t1/color_check.txt"
}

tugas2() {
  judul "Tugas 2: pencarian produk"
  butuh DL1_Mahasiswa.zip; butuh DL2_Mahasiswa.zip
  if [ "$SMOKE" = 1 ]; then PREDIKSI_TEST=0 notebook t2_pencarian/t2_pencarian.ipynb t2_pencarian_smoke.ipynb; return; fi
  tag_ada t2-freeze
  PREDIKSI_TEST=1 notebook t2_pencarian/t2_pencarian.ipynb t2_pencarian.ipynb
  kirim "$UAS_DIR/hasil/t2/pencarian.csv" "$LOCAL_DIR/DL2_Mahasiswa"
}

tugas3() {
  butuh DL3_Mahasiswa.zip
  judul "Tugas 3-A: uji, data, dan baseline"
  ekstrak_dl3 latih
  (cd "$KODE" && python -m pytest -q -p no:cacheprovider)
  (cd "$KODE" && python -m t3_rekomendasi.prepare_data)
  if [ "$SMOKE" = 1 ]; then
    judul "Tugas 3-B: uji cepat"
    RUN=ablation notebook t3_rekomendasi/t3b_model_ablation.ipynb t3b_model_ablation_smoke.ipynb
    RUN=main     notebook t3_rekomendasi/t3b_model_main.ipynb     t3b_model_main_smoke.ipynb
    return
  fi
  (cd "$KODE" && python -m t3_rekomendasi.baseline)
  judul "Tugas 3-B: urutan acak, lalu urutan asli"
  RUN=ablation notebook t3_rekomendasi/t3b_model_ablation.ipynb t3b_model_ablation.ipynb
  RUN=main     notebook t3_rekomendasi/t3b_model_main.ipynb     t3b_model_main.ipynb
  judul "Tugas 3: prediksi test"
  tag_ada t3-freeze
  ekstrak_dl3 test
  (cd "$KODE" && python -m t3_rekomendasi.prepare_data --test)
  RUN=main     notebook t3_rekomendasi/t3b_model_main.ipynb     t3b_model_main.ipynb      # bobot dimuat, bukan dilatih
  kirim "$UAS_DIR/hasil/t3b/rekomendasi.csv" "$LOCAL_DIR/DL3_Mahasiswa"
}

case "$TUGAS" in
  t1) tugas1 ;; t2) tugas2 ;; t3) tugas3 ;;
  semua) tugas1; tugas2; tugas3 ;;
esac
judul "Selesai. CSV ada di $KIRIMAN, notebook dengan keluaran ada di $CATATAN"
