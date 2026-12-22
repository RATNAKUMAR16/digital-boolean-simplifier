import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from simplify import simplify
class SimplifyTests(unittest.TestCase):
 def test_minimum_cover(self): self.assertEqual(simplify([1,3,5,7],3),["--1"])
 def test_validation(self):
  with self.assertRaises(ValueError): simplify([],2)
  with self.assertRaises(ValueError): simplify([4],2)
if __name__=="__main__": unittest.main()
