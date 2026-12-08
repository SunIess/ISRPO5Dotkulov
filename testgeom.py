import unittest
import math
from geometry import (
    RecArea,
    RecPerimeter,
    CircleArea,
    CirclePerimetr,
)

class TestGeometry(unittest.TestCase):
    def testRecArea(self):
        self.assertEqual(RecArea(3, 4), 12)

    def testRecPerimeter(self):
        self.assertEqual(RecPerimeter(3, 4), 14)

    def testCircleArea(self):
        self.assertAlmostEqual(CircleArea(2), 4 * math.pi)

    def testCirclePerimetr(self):
        self.assertAlmostEqual(CirclePerimetr(2), 4 * math.pi)

if __name__ == "__main__":
    unittest.main()
