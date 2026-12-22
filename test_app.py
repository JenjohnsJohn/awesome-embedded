import unittest
from app import Ring

class Tests(unittest.TestCase):
    def test_capacity_and_order(self):
        ring = Ring(2)
        self.assertTrue(ring.put("a"))
        self.assertTrue(ring.put("b"))
        self.assertFalse(ring.put("c"))
        self.assertEqual([ring.get(),ring.get(),ring.get()],["a","b",None])

if __name__ == "__main__":
    unittest.main()
