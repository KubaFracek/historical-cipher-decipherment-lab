"""Offline checks for R5465, the count of Urbino's letter to the Duke of Milan."""
import unittest

from experiments.exp32_sforza_r5465.run import (
    OUT, control, decode, departures, read_edition, table)


class R5465Tests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5465.3.36"] = edition["5465.3.36"].replace("Uenetia", "Roma")
        self.assertEqual([row[0] for row in departures(edition)], ["5465.3.36"])

    def test_every_row_has_an_edition(self):
        self.assertEqual({"5465." + s["row"] for s in decode("5465")}, set(read_edition()))

    def test_the_key_beats_shuffled_keys(self):
        key, best = control(trials=20)
        self.assertGreater(key, best + .5)

    def test_counts_and_saved_table(self):
        self.assertEqual(sum(s["kind"] == "doubtful" for s in decode("5465")), 9)
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
