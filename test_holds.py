import unittest
from holds import Holds
class HoldTests(unittest.TestCase):
    def test_expiry(self):
        h=Holds(":memory:")
        self.addCleanup(h.close)
        h.seed("room",1)
        self.assertTrue(h.hold("a","room",0,10))
        self.assertFalse(h.hold("b","room",1,10))
        self.assertEqual(h.expire(9),0)
        self.assertEqual(h.expire(10),1)
        self.assertEqual(h.expire(10),0)
        self.assertTrue(h.hold("b","room",11,10))
