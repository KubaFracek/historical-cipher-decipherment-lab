"""Offline checks for R5464, the count of Urbino's letter on a secret league."""
import unittest

from experiments.exp35_sforza_r5464.run import (
    OUT, control, decode, departures, read_edition, table)


class R5464Tests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5464.2.26"] = edition["5464.2.26"].replace("Napole", "Roma")
        self.assertEqual([row[0] for row in departures(edition)], ["5464.2.26"])

    def test_every_row_has_an_edition(self):
        self.assertEqual({"5464." + s["row"] for s in decode("5464")}, set(read_edition()))

    def test_the_key_beats_shuffled_keys(self):
        key, best = control(trials=20)
        self.assertGreater(key, best + .5)

    def test_counts_and_saved_table(self):
        self.assertEqual(sum(s["kind"] == "gap" for s in decode("5464")), 5)
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
