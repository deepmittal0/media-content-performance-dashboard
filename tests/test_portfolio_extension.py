import unittest
from media_metrics import completion
class TestMedia(unittest.TestCase):
    def test_rate(self): self.assertEqual(completion(200,165),82.5)
    def test_full(self): self.assertEqual(completion(10,10),100)
    def test_empty(self): self.assertIsNone(completion(0,0))
    def test_zero(self): self.assertEqual(completion(10,0),0)
    def test_invalid(self):
        with self.assertRaises(ValueError): completion(1,2)
    def test_negative(self):
        with self.assertRaises(ValueError): completion(-1,0)
