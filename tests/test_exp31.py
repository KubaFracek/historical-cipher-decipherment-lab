"""Offline checks for two postscripts of Nicodemo Tranchedini."""
import unittest

from experiments.exp31_sforza_nicodemo.run import (
    OUT, RECORDS, decode, departures, read_edition, table)


class NicodemoTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5433.02"] = edition["5433.02"].replace("mile", "cento")
        self.assertEqual([row[0] for row in departures(edition)], ["5433.02"])

    def test_counts_and_saved_table(self):
        doubtful = {r: sum(s["kind"] == "doubtful" for s in decode(r)) for r in RECORDS}
        self.assertEqual(doubtful, {"5433": 0, "5435": 5})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
