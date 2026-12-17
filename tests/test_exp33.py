"""Offline checks for three letters signed Blasius."""
import unittest

from experiments.exp33_sforza_blasio.run import (
    OUT, RECORDS, control, decode, departures, read_edition, table)


class BlasioTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5391.02"] = edition["5391.02"].replace("populo", "duxe")
        self.assertEqual([row[0] for row in departures(edition)], ["5391.02"])

    def test_counts_and_saved_table(self):
        doubtful = {r: sum(s["kind"] == "doubtful" for s in decode(r)) for r in RECORDS}
        self.assertEqual(doubtful, {"5391": 1, "5568": 2, "5574": 2})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_the_old_decipherment_agrees_with_the_key(self):
        ours, best = control()
        self.assertGreater(ours, 0.95)
        self.assertLess(best, 0.5)


if __name__ == "__main__":
    unittest.main()
