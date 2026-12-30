"""Jalankan dari folder code/: python -m pytest common/test_metrics.py"""
import pytest
from common.metrics import average_precision_at_k, hit_rate_at_k, per_case_scores, recall_at_k, summarize

TARGET = ["A", "B", "C"]


def ranking(**pos):
    """Ranking 12 produk dengan target di posisi tertentu, sisanya produk salah."""
    r = [f"x{i}" for i in range(1, 13)]
    for product, rank in pos.items():
        r[rank - 1] = product
    return r


# Tiga angka pertama adalah contoh hitungan di KONTEKS_UAS_DL.md bagian 8.
@pytest.mark.parametrize("pos,expected", [
    (dict(A=1, B=2), 0.667), (dict(A=1, B=12), 0.389), (dict(A=11, B=12), 0.086),
    (dict(A=1, B=2, C=3), 1.0), (dict(), 0.0),
])
def test_ap(pos, expected):
    assert average_precision_at_k(ranking(**pos), TARGET) == pytest.approx(expected, abs=5e-4)


def test_recall_and_hit_ignore_rank():
    for pos in (dict(A=1, B=2), dict(A=11, B=12)):
        assert recall_at_k(ranking(**pos), TARGET) == pytest.approx(2 / 3)
        assert hit_rate_at_k(ranking(**pos), TARGET) == 1.0


def test_target_order_and_duplicates_do_not_matter():
    r = ranking(A=2, B=5)
    assert average_precision_at_k(r, ["C", "B", "A", "A"]) == average_precision_at_k(r, TARGET)


def test_products_after_k_are_ignored():
    assert hit_rate_at_k(ranking() + ["A"], TARGET) == 0.0


def test_duplicate_ranking_and_mismatched_cases_rejected():
    with pytest.raises(ValueError):
        average_precision_at_k(["A", "A"], TARGET)
    with pytest.raises(ValueError):
        per_case_scores({"1": ["A"]}, {"2": ["A"]})


def test_summary_is_mean_over_cases():
    s = per_case_scores({"1": ranking(A=1), "2": ranking()}, {"1": ["A"], "2": ["A"]})
    assert summarize(s)["map@12"] == 0.5
