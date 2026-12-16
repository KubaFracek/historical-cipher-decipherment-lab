"""EXP21 checks using small fixtures. No network or local scans required."""
import unittest

import numpy as np

from experiments.exp21_wessel_dorffler.replay import POLISH, component_areas, decode


class ReadingTests(unittest.TestCase):
    def test_dot_merger_and_fleck(self):
        image = np.full((7, 11), 200, dtype=np.uint8)
        image[1:4, 1:4] = image[1:4, 5:8] = 50
        image[3, 4] = 79
        image[6, 9] = 50
        self.assertEqual(component_areas(image, 75), [9, 9])
        self.assertEqual(component_areas(image, 80), [19])

    def test_g12_unchanged_key(self):
        key = dict(zip("O L* n* n** 7* D V U* O** L J n J* O*".split(),
                       "konrczysiemtua", strict=True))
        word = POLISH["g12"].split()[:13]
        self.assertEqual(decode(" ".join(word), key), "korczynskiemi")
        word[2], word[11] = "n*", "D"
        self.assertEqual(decode(" ".join(word), key), "konczynskiezi")

    def test_clear_gap_null_and_gutter(self):
        key = {"2": "·", "116": "pa", "28": "n", "49": "i", "27": "m"}
        self.assertEqual(decode("2 / 116 28 ~ 49 27 10~", key), "· | pan[?]im[?]")
        with self.assertRaises(KeyError):
            decode("999", key)
