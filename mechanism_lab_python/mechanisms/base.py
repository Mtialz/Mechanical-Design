import json, math
from pathlib import Path
from . import rack_pinion, revolute_hinge, linear_slider, slider_crank, four_bar, compliant_flexure
MODELS=dict(zip(('rack','hinge','slider','crank','four','flex'),(rack_pinion,revolute_hinge,linear_slider,slider_crank,four_bar,compliant_flexure)))
PARAMETERS=json.loads(Path(__file__).with_name('parameters.json').read_text(encoding='utf-8'))
def defaults(name): return {key:default for key,label,default,low,high,step in PARAMETERS[name]}
def parameters(name, values):
 if not isinstance(values,dict): raise ValueError('parameters must be an object')
 if set(values)-set(defaults(name)): raise ValueError('Unknown parameter')
 p=defaults(name)
 for key,label,default,low,high,step in PARAMETERS[name]:
  v=float(values.get(key,default))
  if not math.isfinite(v) or not low<=v<=high: raise ValueError(f'{key} outside bounds')
  if key=='z' and v!=int(v): raise ValueError('Tooth count must be an integer')
  if key=='branch' and v not in (-1,1): raise ValueError('Branch must be ±1')
  p[key]=v
 return p
def evaluate(name, values, q):
 p=parameters(name,values); m=MODELS[name]; q=float(q); lo,hi=m.domain(p)
 if not math.isfinite(q) or not lo<=q<=hi: raise ValueError('Input outside domain')
 return dict(output=m.solve(q,p),derived=m.derive(p,q),warnings=m.check(p,q))
def curve(name,values):
 p=parameters(name,values); m=MODELS[name]; lo,hi=m.domain(p)
 return [[lo+(hi-lo)*i/360,m.solve(lo+(hi-lo)*i/360,p)] for i in range(361)]
