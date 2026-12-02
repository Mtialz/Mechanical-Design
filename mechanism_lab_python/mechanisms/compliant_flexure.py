def domain(p): return 0,p['F']
def inertia(p): return p['b']*p['h']**3/12
def solve(q,p): return q*p['L']**3/(3*p['E']*inertia(p))
def stress(q,p): return 6*q*p['L']/(p['b']*p['h']**2)
def derive(p,q): return [('Second moment of area',inertia(p),'mm⁴'),('Tip stiffness',3*p['E']*inertia(p)/p['L']**3,'N/mm'),('Root bending stress',stress(q,p),'MPa'),('Deflection / length',100*solve(q,p)/p['L'],'%'),('Stress safety ratio',p['strength']/stress(q,p) if q else None,'')]
def check(p,q):
 w=[]
 if solve(p['F'],p)/p['L']>.1: w.append('At maximum force, δ/L exceeds 10%: linear small-deflection assumption questionable.')
 if stress(p['F'],p)>p['strength']: w.append('Maximum load exceeds entered allowable stress.')
 return w
