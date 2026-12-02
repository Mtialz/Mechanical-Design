from math import radians,sin,cos,sqrt

def domain(p): return 0,360
def pose(q,p):
 a=radians(q); x=p['r']*cos(a); y=p['r']*sin(a); d=p['l']**2-(p['e']-y)**2
 return None if d<0 else (x,y,x+sqrt(d))
def solve(q,p):
 a,b=pose(q,p),pose(0,p)
 return a[2]-b[2] if a is not None and b is not None else None
def derive(p,q): return [('Rod / crank ratio',p['l']/p['r'],''),('Full rotation margin',p['l']-p['r']-abs(p['e']),'mm'),('Inline nominal stroke',2*p['r'],'mm')]
def check(p,q): return ['Full rotation not guaranteed; toggle or unreachable configurations possible.'] if p['l']<=p['r']+abs(p['e']) else []
