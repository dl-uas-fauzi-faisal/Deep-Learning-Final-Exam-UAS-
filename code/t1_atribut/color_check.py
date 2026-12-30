"""Memeriksa apakah warna kain putih-krem dan hitam-navy memang tumpang tindih di gambar validasi.

Warna diukur sebagai median CIELAB pada 140 x 140 piksel di tengah gambar. Nilai b* positif berarti
kekuningan, negatif berarti kebiruan. Distribusi memakai pakaian atas dan gaun/rok yang polos, supaya warna
motif tidak ikut terukur. Titik menandai contoh salah yang tampil di gambar confused_*.png.

    python color_check.py /path/DL1_Mahasiswa figures/color_overlap.png
"""
import io
import sys
import zipfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

WRONG = {
    "putih": ["I106494", "I023995", "I128430", "I043617"], "krem": ["I042788", "I080916", "I099062", "I015942"],
    "hitam": ["I045643", "I126783", "I089581", "I134100"], "navy": ["I093244", "I089553", "I106813", "I083248"],
}
GARMENTS = ["kaus", "kemeja", "gaun", "sweter", "rok", "jaket", "hoodie"]
RGB2XYZ = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])


def center_b(img):
    a = np.asarray(img.convert("RGB").crop((186, 186, 326, 326)), float).reshape(-1, 3) / 255
    a = np.where(a > 0.04045, ((a + 0.055) / 1.055) ** 2.4, a / 12.92)
    xyz = a @ RGB2XYZ.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return float(np.median(200 * (f[:, 1] - f[:, 2])))


def main(root, out):
    val = pd.read_csv(f"{root}/validation.csv")
    wrong_ids = sum(WRONG.values(), [])
    plain = (val.pattern == "polos") & val.category.isin(GARMENTS)
    sub = val[val.color.isin(WRONG) & (plain | val.image_id.isin(wrong_ids))].copy()
    values = {}
    for shard, rows in sub.groupby("shard"):
        with zipfile.ZipFile(f"{root}/{shard}") as z:
            for i in rows.image_id:
                values[i] = center_b(Image.open(io.BytesIO(z.read(i + ".jpg"))))
    sub["b"] = sub.image_id.map(values)
    ref = sub[plain.loc[sub.index]]
    print(ref.groupby("color").b.describe(percentiles=[0.05, 0.5, 0.95]).round(1).to_string())
    print(sub[sub.image_id.isin(wrong_ids)][["image_id", "color", "b"]].sort_values("color").round(1).to_string(index=False))

    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    for ax, pair, colors in ((axes[0], ("putih", "krem"), ("#6B7A8F", "#C98B2B")), (axes[1], ("hitam", "navy"), ("#333333", "#3B5BDB"))):
        for k, (name, c) in enumerate(zip(pair, colors)):
            ax.hist(ref[ref.color == name].b, bins=30, density=True, alpha=0.45, color=c, label=f"label {name}")
            pts = sub[sub.image_id.isin(WRONG[name])].b
            ax.plot(pts, [-0.004 - 0.005 * k] * len(pts), "v", color=c, ms=8, label=f"{name}, salah diprediksi")
        ax.set(xlabel="b* di tengah gambar (kebiruan <-> kekuningan)", ylabel="kepadatan", title=f"{pair[0]} dan {pair[1]}")
        ax.legend(fontsize=8)
        ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    plt.savefig(out, dpi=150)


if __name__ == "__main__":
    main(*sys.argv[1:3])
