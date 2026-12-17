"""Offline checks for two slips from Genoa on the galleys."""
import unittest

from experiments.exp34_sforza_galee.run import (
    OUT, RECORDS, control, decode, departures, read_edition, table)


class GaleeTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5459.04"] = edition["5459.04"].replace("loro", "noi")
        self.assertEqual([row[0] for row in departures(edition)], ["5459.04"])

    def test_counts_and_saved_table(self):
        nulls = {r: sum(s["kind"] == "null" for s in decode(r)) for r in RECORDS}
        self.assertEqual(nulls, {"5459": 24, "5460": 37})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_the_blasio_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.8)


if __name__ == "__main__":
    unittest.main()
