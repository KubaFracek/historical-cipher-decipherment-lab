"""Offline checks for the R5528 sign list, key and edition."""
from collections import Counter
import unittest

from experiments.exp23_sforza_r5528.run import (OUT, decode, read_edition, read_key,
                                                read_signs, table, units)


class R5528Tests(unittest.TestCase):
    def setUp(self):
        self.key = read_key()
        self.records = decode(read_signs(), self.key)

    def test_units(self):
        self.assertEqual(units("an {che} d?"), ["a", "n", "che", "d", "?"])

    def test_edition_follows_every_valued_sign(self):
        edition = read_edition()
        self.assertEqual(sorted(edition), list(range(1, 20)))
        for line, words in edition.items():
            self.assertEqual(units(words), [r["value"] for r in self.records
                                            if r["line"] == line and r["value"]])

    def test_counts_and_saved_table(self):
        kinds = Counter(r["kind"] for r in self.records)
        self.assertEqual(len(self.records), 784)
        self.assertEqual(kinds["open"], 1)
        self.assertEqual({r["sign"] for r in self.records}, set(self.key))
        self.assertEqual(OUT.read_text(encoding="utf8"), table(self.records))


if __name__ == "__main__":
    unittest.main()
