import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'SMFSWcolor'))

from CIEobs import CIEObs
from colCIELab import ColCIELab
from colXYZ import ColXYZ
from colorConv import CIELabtoXYZ, XYZtoCIELab


class TestCIELab(unittest.TestCase):
    def test_black_and_reference_white(self):
        for illuminant in ('D50', 'D65'):
            obs = CIEObs(illum=illuminant)
            self.assertEqual(CIELabtoXYZ(0, 0, 0, obs), (0, 0, 0))
            self.assertEqual(CIELabtoXYZ(100, 0, 0, obs),
                             (obs.ref_X, obs.ref_Y, obs.ref_Z))

    def test_round_trip(self):
        obs = CIEObs()
        for xyz in ((0.2, 0.3, 0.1), (41.2456, 21.2673, 1.9334),
                    (18.0438, 7.2175, 95.0304)):
            lab = XYZtoCIELab(*xyz, obs=obs)
            result = CIELabtoXYZ(*lab, obs=obs)
            for actual, expected in zip(result, xyz):
                self.assertAlmostEqual(actual, expected)

    def test_from_cielab_accepts_tuple_and_color(self):
        white = ColXYZ()
        expected = [white.ref_X, white.ref_Y, white.ref_Z]
        self.assertEqual(white.fromCIELab((100, 0, 0)).refs(), expected)
        self.assertEqual(white.fromCIELab(ColCIELab(100, 0, 0)).refs(), expected)


if __name__ == '__main__':
    unittest.main()
