"""Offline checks for the two letters on the bishop of Veroli, R5500 and R5553."""
import unittest

from experiments.exp37_sforza_verulano.run import (
    OUT, control, decode, departures, read_edition, table)


class VerulanoTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5500.18"] = edition["5500.18"].replace("Parma", "Roma")
        self.assertEqual([row[0] for row in departures(edition)], ["5500.18"])

    def test_counts_and_saved_table(self):
        for rec, counts in (("5500", (907, 4)), ("5553", (1004, 4))):
            kinds = [r["kind"] for r in decode(rec)]
            self.assertEqual((kinds.count("sign"), kinds.count("doubtful")), counts)
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_other_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.5)


if __name__ == "__main__":
    unittest.main()
