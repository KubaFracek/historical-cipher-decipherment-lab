"""Synthetic checks for the R5464 image comparison. No scans required."""
import unittest

import numpy as np
from PIL import Image, ImageDraw

from experiments.exp15_sforza_overclustered_deep_siege.image_check import (bridge, feature, union, vote)


def page(joined):
    im = Image.new("L", (200, 100), 200)
    d = ImageDraw.Draw(im)
    d.ellipse((40, 40, 56, 56), outline=40, width=3)
    d.ellipse((90, 40, 106, 56), outline=40, width=3)
    if joined:
        d.line((56, 48, 90, 48), fill=40, width=3)
    return im


class ImageCheckTests(unittest.TestCase):
    left, right = (40, 40, 17, 17), (90, 40, 17, 17)

    def test_union(self):
        self.assertEqual(union(self.left, self.right), (40, 40, 67, 17))

    def test_bridge_separates_joined_rings(self):
        self.assertGreater(bridge(page(True), self.left, self.right), 100)
        self.assertEqual(bridge(page(False), self.left, self.right), 0)

    def test_feature_ignores_position(self):
        im = page(True)
        self.assertAlmostEqual(float(feature(im, self.left) @ feature(im, self.left)), 1)
        self.assertGreater(float(feature(page(False), self.left) @ feature(page(False), self.right)), .99)

    def test_vote_leaves_out_tested_row(self):
        got = vote(np.array([.9, .8, .7]), [5, 6, 7], ["m", "t", "t"], 5, k=2)
        self.assertEqual(dict(got), {"t": 2})


if __name__ == "__main__":
    unittest.main()
