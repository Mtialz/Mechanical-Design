def domain(p): return 0,100
def solve(q,p): return q/100*p['T']
def available(p): return p['rail']-p['car']-2*p['end']
def derive(p,q): return [('Available stroke',available(p),'mm'),('Guide inner width',p['w']+2*p['clear'],'mm'),('Guide outer width',p['w']+2*(p['clear']+p['wall']),'mm')]
def check(p,q): return ['Requested stroke exceeds usable guide length.'] if p['T']>available(p) else []
