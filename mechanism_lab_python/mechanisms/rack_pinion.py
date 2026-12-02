from math import pi, radians, sin, tan

def domain(p): return -p['limit'],p['limit']
def solve(q,p): return p['m']*p['z']/2*radians(q)
def derive(p,q):
 m,z=p['m'],p['z']; r=m*z/2
 return [('Pitch diameter',2*r,'mm'),('Outside diameter',2*(r+m),'mm'),('Root diameter',2*(r-1.25*m),'mm'),('Circular pitch',pi*m,'mm'),('Travel / revolution',2*pi*r,'mm'),('Requested total travel',2*solve(p['limit'],p),'mm'),('Face width',p['thick'],'mm')]
def check(p,q):
 m,z=p['m'],p['z']; r=m*z/2; a=radians(p['alpha']); w=[]
 if p['bore']>=2*(r-1.25*m): w.append('Bore reaches root diameter.')
 if solve(p['limit'],p)+pi*m>p['L']/2: w.append('Requested travel approaches or exceeds rack end engagement.')
 if z<2/sin(a)**2: w.append('Undercut risk for standard unshifted teeth.')
 if pi*m/4-p['backlash']/4-m*tan(a)<=0: w.append('Rack tip thickness is non-positive.')
 return w
