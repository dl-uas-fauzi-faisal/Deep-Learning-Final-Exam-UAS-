"""Uji dengan transaksi buatan. Dari folder code/: python -m pytest t3_rekomendasi"""
from datetime import datetime

import polars as pl
from t3_rekomendasi import prepare_data as p

CUT = datetime(2025, 10, 1)


def make_orders(rows):
    return pl.DataFrame(rows, orient="row", schema={
        "customer_id": pl.Int32, "timestamp": pl.Datetime("ms"), "order_id": pl.Int32,
        "basket": pl.List(pl.Int32)})


def test_target_is_first_order_and_history_stops_before_cutoff():
    # order_id sengaja tidak urut waktu.
    ex = p.build_examples(make_orders([
        (1, datetime(2025, 9, 30, 23, 59, 59), 5, [7]),
        (1, datetime(2025, 9, 1), 9, [3, 4]),
        (1, CUT, 2, [8]),
        (1, datetime(2025, 10, 5), 1, [9]),
    ]), CUT)
    assert ex["items"].to_list() == [[3, 4, 7]]
    assert ex["order_idx"].to_list() == [[1, 1, 2]]
    assert ex["target"].to_list() == [[8]]


def test_customers_without_history_or_without_target_are_excluded():
    ex = p.build_examples(make_orders([
        (1, datetime(2025, 10, 2), 1, [1]),                                       # tanpa riwayat
        (2, datetime(2025, 9, 2), 2, [1]),                                        # tanpa target
        (3, datetime(2025, 9, 2), 3, [1]), (3, datetime(2025, 10, 29), 4, [2]),   # hari ke-29
    ]), CUT)
    assert len(ex) == 0


def test_truncation_keeps_latest_orders():
    h = p.build_histories(make_orders(
        [(1, datetime(2025, 1, 1 + i), i, [i + 1]) for i in range(25)]), CUT)
    assert h["n_prior_orders"].to_list() == [25]
    assert h["items"].to_list() == [list(range(6, 26))]
    assert h["order_idx"].to_list() == [list(range(1, 21))]


def test_case_without_history_gets_empty_list_and_keeps_case_order():
    h = p.build_histories(make_orders([(1, datetime(2025, 9, 1), 1, [5])]), CUT)
    cases = pl.DataFrame({"case_id": ["b", "a"], "customer_id": [99, 1]})
    out = p.finalize(p.attach_cases(cases, h), has_target=False)
    assert out["case_id"].to_list() == ["b", "a"]
    assert out["items"].to_list() == [[], [5]]
    assert out["n_prior_orders"].to_list() == [0, 1]


def test_shuffle_keeps_baskets_and_is_reproducible():
    h = p.build_histories(make_orders(
        [(c, datetime(2025, 1, 1 + i), 100 * c + i, [10 * i + 1, 10 * i + 2])
         for c in range(1, 30) for i in range(6)]), CUT)
    a, b = p.shuffle_orders(h), p.shuffle_orders(h)
    assert a.equals(b) and not a.equals(h)

    def baskets(items, idx):
        out = {}
        for i, o in zip(items, idx):
            out.setdefault(o, []).append(i)
        return sorted(map(tuple, out.values()))
    for x, y in zip(h.iter_rows(named=True), a.iter_rows(named=True)):
        assert baskets(x["items"], x["order_idx"]) == baskets(y["items"], y["order_idx"])
        assert y["order_idx"] == sorted(y["order_idx"]) and set(y["order_idx"]) == set(range(1, 7))
