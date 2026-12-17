"""Offline checks for the letters from Genoa in sign family L."""
import unittest

from experiments.exp42_sforza_fiesco.run import (
    OUT, RECORDS, control, decode, departures, read_edition, table)

COUNTS = {  # record: (sign, doubtful, null, gap)
    "5564": (490, 1, 19, 0),
    "5565": (957, 1, 87, 0),
    "5582": (706, 1, 45, 2),
    "5583": (439, 0, 56, 0),
    "5584": (537, 1, 50, 3),
}


class FiescoTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5565.08"] = edition["5565.08"].replace("Marsilia", "Messina")
        edition["5584.05"] = edition["5584.05"].replace("Fiescho", "Doria")
        self.assertEqual([row[0] for row in departures(edition)], ["5565.08", "5584.05"])

    def test_counts_and_saved_table(self):
        self.assertEqual(sorted(COUNTS), sorted(RECORDS))
        for rec, want in COUNTS.items():
            kinds = [r["kind"] for r in decode(rec)]
            got = tuple(kinds.count(k) for k in ("sign", "doubtful", "null", "gap"))
            self.assertEqual(got, want, rec)
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_other_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.5)


if __name__ == "__main__":
    unittest.main()
