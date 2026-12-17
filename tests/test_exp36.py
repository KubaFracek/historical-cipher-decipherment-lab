"""Offline checks for the cipher summary of articles R5493."""
import unittest

from experiments.exp36_sforza_summario.run import (
    OUT, control, decode, departures, read_edition, table)


class SummarioTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5493.7"] = edition["5493.7"].replace("obedire", "servire")
        self.assertEqual([row[0] for row in departures(edition)], ["5493.7"])

    def test_counts_and_saved_table(self):
        kinds = [r["kind"] for r in decode("5493")]
        self.assertEqual((kinds.count("sign"), kinds.count("doubtful")), (611, 1))
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_other_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.5)


if __name__ == "__main__":
    unittest.main()
