"""Offline checks for the R5581 sign list and edition."""
import unittest

from experiments.exp23_sforza_r5528.run import table
from experiments.exp26_sforza_r5581.run import HERE, OUT, compare, read_records, read_rows


class R5581Tests(unittest.TestCase):
    def setUp(self):
        self.records = read_records()
        self.edition = read_rows(HERE / "edition.txt")

    def test_edition_follows_every_valued_sign(self):
        self.assertEqual(len(self.edition), 74)
        self.assertEqual(compare(self.records, self.edition), [])

    def test_a_changed_word_is_reported(self):
        changed = {**self.edition, "2.35": "ri"}
        self.assertEqual(compare(self.records, changed), ["2.35"])

    def test_counts_and_saved_table(self):
        self.assertEqual(sum(r["kind"] == "damaged" for r in self.records), 5)
        self.assertEqual(OUT.read_text(encoding="utf8"), table(self.records))


if __name__ == "__main__":
    unittest.main()
