"""Offline checks for the letter from Sarzana, R5562 (sign family B)."""
import unittest

from experiments.exp39_sforza_sarzana.run import (
    OUT, control, decode, departures, read_edition, table)


class SarzanaTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5562.14"] = edition["5562.14"].replace("Sarzane", "Savone")
        self.assertEqual([row[0] for row in departures(edition)], ["5562.14"])

    def test_counts_and_saved_table(self):
        kinds = [r["kind"] for r in decode("5562")]
        self.assertEqual((kinds.count("sign"), kinds.count("doubtful")), (685, 2))
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_other_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.5)


if __name__ == "__main__":
    unittest.main()
