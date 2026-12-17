import csv
from pathlib import Path

from experiments.exp40_sforza_second_check.run import compare, PAGES, read_rows

HERE = Path(__file__).resolve().parents[1] / "experiments/exp40_sforza_second_check"


def test_alignment_sorts_places():
    ours = [("01", "a b c d " * 6)]
    his = [("01", "X Y Z W " * 5 + "X Y Q W")]
    ours, his = [(n, s.split()) for n, s in ours], [(n, s.split()) for n, s in his]
    r = compare(his, ours)
    assert r["agree"] == 23 and len(r["differ"]) == 1 and not r["only"]


def test_one_sided_sign():
    ours = [("01", ("a b c d " * 6).split())]
    his = [("01", ("X Y Z W " * 3 + "R " + "X Y Z W " * 3).split())]
    r = compare(his, ours)
    assert r["agree"] >= 23 and len(r["only"]) == 1


def test_our_pages_read():
    for folder, prefix in PAGES.values():
        assert read_rows(folder / "signs.txt", prefix)


def test_adjudication_table():
    rows = list(csv.DictReader(open(HERE / "adjudication_r5528.tsv", encoding="utf8"), delimiter="\t"))
    assert rows and all(r["verdict"] in {"ours", "both open", "same sign", "same letter"} for r in rows)
    assert sum(r["verdict"] == "both open" for r in rows) == 1


def test_adjudication_r5579():
    rows = list(csv.DictReader(open(HERE / "adjudication_r5579.tsv", encoding="utf8"), delimiter="\t"))
    assert rows and all(r["verdict"] in {"ours", "ours by sense", "same sign"} for r in rows)


def test_adjudication_r5488():
    rows = list(csv.DictReader(open(HERE / "adjudication_r5488.tsv", encoding="utf8"), delimiter="\t"))
    assert rows and all(r["verdict"] in {"ours", "ours by sense", "same sign"} for r in rows)
    assert all(len(r) == 6 and None not in r.values() for r in rows)
