"""Offline checks for the letter on peace and the march from Basel, R5462."""
import unittest

from experiments.exp38_sforza_basilea.run import (
    OUT, control, decode, departures, read_edition, table, words)


class BasileaTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5462.14"] = edition["5462.14"].replace("Basilea", "Bologna")
        self.assertEqual([row[0] for row in departures(edition)], ["5462.14"])

    def test_counts_words_and_saved_table(self):
        kinds = [r["kind"] for r in decode("5462")]
        self.assertEqual((kinds.count("sign"), kinds.count("doubtful")), (427, 2))
        self.assertIn("florini", words())
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_other_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.5)


if __name__ == "__main__":
    unittest.main()
