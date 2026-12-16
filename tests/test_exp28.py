"""Offline checks for three letters of Johannes Bonus."""
import unittest

from experiments.exp28_sforza_bonus.run import (
    OUT, RECORDS, decode, departures, read_edition, table)


class BonusTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5522.04"] = edition["5522.04"].replace("figlolo", "fiolo")
        self.assertEqual([row[0] for row in departures(edition)], ["5522.04"])

    def test_every_row_has_an_edition(self):
        rows = {(r, s["row"]) for r in RECORDS for s in decode(r)}
        self.assertEqual(len(rows), len(read_edition()))

    def test_counts_and_saved_table(self):
        doubtful = {r: sum(s["kind"] == "doubtful" for s in decode(r)) for r in RECORDS}
        self.assertEqual(doubtful, {"5516": 2, "5519": 0, "5522": 2})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
