"""Run: python3 -m unittest discover -s path/to/this/directory"""
import unittest
from frame_probe import mask, measure


class Probe(unittest.TestCase):
    def setUp(self):
        self.white = bytes((255, 255, 255, 255))
        self.black = bytes((0, 0, 0, 255))
        self.rgb = self.black * 4 + self.white + self.black * 4
        self.s = bytes((0, 0, 0, 0, 1, 0, 0, 0, 0))

    def test_isolated_pixel(self):
        d = measure(3, 3, self.rgb, self.s, self.s)
        self.assertEqual((d['boundary_pairs'], d['abs_linear_edge_delta_median']), (4, 1))
        self.assertFalse(d['visible_touches_frame'])

    def test_partial_occlusion(self):
        d = measure(3, 3, self.rgb, self.s, bytes((0,0,0,0,1,1,0,0,0)))
        self.assertEqual(d['visible_fraction'], .5)

    def test_hidden_and_crop(self):
        d = measure(3, 3, self.rgb, bytes(9), self.s)
        self.assertEqual(d['visible_fraction'], 0)
        self.assertIsNone(d['abs_linear_edge_delta_median'])
        self.assertTrue(measure(1, 1, self.white, b'\1', b'\1')['visible_touches_frame'])

    def test_invalid_pair(self):
        for v, s in [(self.s, bytes(9)), (bytes([1]*9), self.s), (self.s[1:], self.s)]:
            with self.assertRaises(ValueError):
                measure(3, 3, self.rgb, v, s)

    def test_matte(self):
        self.assertEqual(mask(self.black + self.white), b'\0\1')
        with self.assertRaises(ValueError):
            mask(bytes((255, 100, 0, 255)))


if __name__ == '__main__':
    unittest.main()
