"""Metrik ranking untuk Tugas 3 (dan bisa dipakai Tugas 2).

Setiap kasus punya satu ranking berisi k produk berbeda dan satu himpunan target.
Urutan di dalam target tidak bermakna. Pembelian ulang dihitung sama seperti
pembelian baru, karena metrik hanya memeriksa apakah produk ada di target.
"""
import numpy as np


def _hits(ranked, target, k):
    ranked = list(ranked)[:k]
    if len(set(ranked)) != len(ranked):
        raise ValueError("Ada produk berulang dalam satu ranking")
    target = set(target)
    if not target:
        raise ValueError("Target kosong, metrik tidak terdefinisi")
    return np.array([p in target for p in ranked], dtype=float), len(target)


def average_precision_at_k(ranked, target, k=12):
    """Rata-rata precision di setiap posisi temuan, dibagi min(|target|, k)."""
    hits, n_target = _hits(ranked, target, k)
    if hits.sum() == 0:
        return 0.0
    precision = hits.cumsum() / np.arange(1, len(hits) + 1)
    return float((precision * hits).sum() / min(n_target, k))


def recall_at_k(ranked, target, k=12):
    """Bagian isi target yang ditemukan."""
    hits, n_target = _hits(ranked, target, k)
    return float(hits.sum() / n_target)


def hit_rate_at_k(ranked, target, k=12):
    """1 jika minimal satu produk target ditemukan, selain itu 0."""
    hits, _ = _hits(ranked, target, k)
    return float(hits.any())


def per_case_scores(rankings, targets, k=12):
    """Skor tiap kasus. `rankings` dan `targets` adalah dict case_id -> daftar produk."""
    if set(rankings) != set(targets):
        raise ValueError("case_id pada ranking dan target tidak sama")
    ids = sorted(targets)
    pairs = [(rankings[i], targets[i]) for i in ids]
    return {
        "case_id": ids,
        f"map@{k}": np.array([average_precision_at_k(r, t, k) for r, t in pairs]),
        f"recall@{k}": np.array([recall_at_k(r, t, k) for r, t in pairs]),
        f"hit_rate@{k}": np.array([hit_rate_at_k(r, t, k) for r, t in pairs]),
    }


def summarize(scores, mask=None):
    """Rata-rata per metrik, seluruh kasus atau hanya kasus pada `mask`."""
    out = {}
    for name, values in scores.items():
        if name == "case_id":
            continue
        out[name] = float(values.mean() if mask is None else values[mask].mean())
    return out
