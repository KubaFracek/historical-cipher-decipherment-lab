"""Offline checks for the R5488 sign list and edition."""
import unittest

from experiments.exp23_sforza_r5528.run import table
from experiments.exp25_sforza_r5488.run import HERE, OUT, compare, read_records, read_rows


class R5488Tests(unittest.TestCase):
    def setUp(self):
        self.records = read_records()
        self.edition = read_rows(HERE / "edition.txt")

    def test_edition_follows_every_valued_sign(self):
        self.assertEqual(len(self.edition), 31)
        self.assertEqual(compare(self.records, self.edition), [])

    def test_a_changed_word_is_reported(self):
        changed = {**self.edition, "31": "ri"}
        self.assertEqual(compare(self.records, changed), ["31"])

    def test_counts_and_saved_table(self):
        self.assertEqual(sum(r["kind"] == "open" for r in self.records), 0)
        self.assertEqual(OUT.read_text(encoding="utf8"), table(self.records))


if __name__ == "__main__":
    unittest.main()
