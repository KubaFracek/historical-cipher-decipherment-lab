"""Offline checks for the Duke's five letters to Otto del Carretto."""
import unittest

from experiments.exp30_sforza_carretto.run import (
    OUT, RECORDS, control, decode, departures, read_edition, table)


class CarrettoTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5449.01"] = edition["5449.01"].replace("papa", "cardinale")
        self.assertEqual([row[0] for row in departures(edition)], ["5449.01"])

    def test_old_decipherment_agrees_better_than_shuffled_keys(self):
        key, best = control(trials=50)
        self.assertGreater(key, 0.9)
        self.assertLess(best, 0.5)

    def test_counts_and_saved_table(self):
        doubtful = {r: sum(s["kind"] == "doubtful" for s in decode(r)) for r in RECORDS}
        self.assertEqual(doubtful, {"5530": 0, "5487": 6, "5486": 1, "5449": 0, "5448": 0})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
