from math import radians,degrees,sin,cos,sqrt,hypot,atan2

def domain(p): return 0,360
def pose(q,p):
 a,b,c,d=(p[k] for k in 'abcd'); A=(a*cos(radians(q)),a*sin(radians(q))); dx=d-A[0]; dy=-A[1]; D=hypot(dx,dy)
 if D<1e-9 or D>b+c or D<abs(b-c): return None
 u=(b*b-c*c+D*D)/(2*D); h=sqrt(max(0,b*b-u*u))*(-1 if p['branch']<0 else 1)
 B=(A[0]+u*dx/D-h*dy/D,A[1]+u*dy/D+h*dx/D)
 P=(A[0]+(B[0]-A[0])*p['u']/100-(B[1]-A[1])*p['v']/b,A[1]+(B[1]-A[1])*p['u']/100+(B[0]-A[0])*p['v']/b)
 return A,B,P
def solve(q,p):
 v=pose(q,p); return degrees(atan2(v[1][1],v[1][0]-p['d'])) if v else None
def derive(p,q):
 a,b,c,d=(p[k] for k in 'abcd'); v=sorted([a,b,c,d]); return [('Grashof margin',v[1]+v[2]-v[0]-v[3],'mm'),('Closure upper margin',b+c-d-a,'mm'),('Closure lower margin',abs(d-a)-abs(b-c),'mm')]
def check(p,q):
 a,b,c,d=(p[k] for k in 'abcd'); return ['Full crank revolution may encounter a singular or unreachable pose.'] if d==a or b+c<=d+a or abs(d-a)<=abs(b-c) else []
