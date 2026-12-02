import unittest, math
from mechanisms.base import defaults,evaluate,curve,MODELS
from mechanisms.four_bar import pose
class Models(unittest.TestCase):
 def test_all(self):
  for name in MODELS:
   p=defaults(name); rows=curve(name,p); self.assertEqual(len(rows),361); self.assertTrue(all(y is not None and math.isfinite(y) for _,y in rows),name)
 def test_rack(self): self.assertAlmostEqual(evaluate('rack',defaults('rack'),90)['output'],10*math.pi)
 def test_hinge(self): self.assertAlmostEqual(evaluate('hinge',defaults('hinge'),90)['output'],45)
 def test_slider(self):
  p=defaults('slider'); p['rail']=50; self.assertTrue(evaluate('slider',p,100)['warnings'])
 def test_crank(self): self.assertAlmostEqual(evaluate('crank',defaults('crank'),180)['output'],-44)
 def test_four(self):
  p=defaults('four'); A,B,P=pose(45,p); self.assertAlmostEqual(math.dist(A,B),p['b']); self.assertAlmostEqual(math.dist(B,(p['d'],0)),p['c'])
 def test_flex(self): self.assertAlmostEqual(evaluate('flex',defaults('flex'),5)['output'],5*50**3/(3*2500*27))
 def test_bounds(self):
  with self.assertRaises(ValueError): evaluate('rack',{'m':0},0)
if __name__=='__main__': unittest.main()
