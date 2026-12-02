from math import radians,sin,cos

def domain(p): return 0,p['max']
def solve(q,p): return p['L']*sin(radians(q))
def derive(p,q): return [('Tip X',p['L']*cos(radians(q)),'mm'),('Arc travel',p['L']*radians(q),'mm'),('Barrel bore',p['pin']+2*p['clear'],'mm'),('Barrel OD',p['pin']+2*(p['clear']+p['wall']),'mm')]
def check(p,q): return ['Leaf thickness exceeds barrel diameter. Check connection geometry.'] if p['t']>p['pin']+2*(p['clear']+p['wall']) else []
