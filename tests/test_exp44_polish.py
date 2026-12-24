import tempfile
import unittest
from pathlib import Path

from experiments.exp44_polish_delegation.run import (
    audit, control, digits, distance, pair_table, queue, read, write,
)


class TestPolishQA(unittest.TestCase):
    def test_numeric_only(self):
        self.assertEqual(digits("12{rok 1771?} 3?"), "123?")
        with self.assertRaises(ValueError):
            digits("12{34")
        with self.assertRaises(ValueError):
            digits("A14")

    def test_insertions_not_misaligned_suffixes(self):
        self.assertEqual(distance("123456", "1223456"), 1)
        self.assertEqual(distance("1?23456", "1223456"), 1)
        self.assertEqual(distance("", "9"), 1)

    def test_comparison(self):
        a = {(1, 1): "10102020", (1, 2): "1020{a}1020"}
        b = {(1, 1): "1010?020", (1, 2): "1020{b}1020"}
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            result = audit(a, b, root)
            self.assertEqual(result["matching"], 1)
            self.assertEqual(result["edits"], 1)
            self.assertIn("uncertain", queue(b)[1, 1])
            with self.assertRaises(ValueError):
                audit(a, {}, root)
            p = root/"duplicate.tsv"
            write(p, "page line tokens", [(1, 1, "35"), (1, 1, "98")])
            with self.assertRaises(ValueError):
                read(p)

    def test_no_vocabulary_leakage(self):
        a = {(3, 1): "123412341234", (1, 1): "565656565656", (2, 1): "123412"}
        stats = control(a, n=10)
        self.assertEqual(stats["p3_vocabulary"], ["12", "34"])
        self.assertEqual(stats["p1_p2_hits_total"][0], 3)
        self.assertEqual(stats, control(a, n=10))

    def test_partial_pairs_preserved(self):
        a = {(3, 1): "123412341", (3, 2): "2341234", (3, 3): "1234?2"}
        for p, line, head, body, tail, join, check in pair_table(a):
            self.assertEqual(head+body.replace(" ", "")+tail, a[p, line])
