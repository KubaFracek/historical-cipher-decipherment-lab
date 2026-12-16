"""Small independent fixtures for the Wessel and Dörffler review."""
import unittest

from experiments.exp21_wessel_dorffler.review import fits, read_rows, review


class ReviewTests(unittest.TestCase):
    def test_initial_key_must_reproduce_row(self):
        key = {"n*": "n"}
        self.assertEqual(read_rows(["s26-g01\tn* ?\tn_"], key), {"s26-g01": ["n*", "?"]})
        with self.assertRaises(ValueError):
            read_rows(["s26-g01\tn*\tr"], key)

    def test_preserve_coordinates_and_source(self):
        src = {"s28-g13": ["L", "?", "J"]}
        changed = review(src, {}, [(28, 13, 2, "?", "JOIN")])
        self.assertEqual(changed["s28-g13"], ["L", "JOIN", "J"])
        self.assertEqual(src["s28-g13"][1], "?")
        with self.assertRaises(ValueError):
            review(src, {}, [(28, 13, 1, "?", "JOIN")])

    def test_digit_budget_and_clipped_prefix(self):
        key = {"102": "le", "38": "y", "47": "g", "77": "de", "60": "t"}
        groups = ["10?", "38", "47", "60"]
        self.assertFalse(fits(key, "leydet", groups, 0))
        self.assertEqual(fits(key, "leydet", groups, 1), [(1, ("102", "38", "77", "60"))])
        self.assertFalse(fits(key, "leydet", ["11?"] + groups[1:], 1))

    def test_hidden_syllable_depends_on_group_count(self):
        key = {"92": "he", "22": "h", "48": "h", "18": "e", "44": "e"}
        self.assertEqual(fits(key, "he", ["*"], 0), [(0, ("92",))])
        self.assertEqual(len(fits(key, "he", ["*", "*"], 0)), 4)
        self.assertEqual(fits(key, "he", ["*", "*", "*"], 0), [])
