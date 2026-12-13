# SPDX-License-Identifier: MIT
"""Reproduce the orientation comparison. Requires numpy, sympy, scipy, matplotlib."""
if not __debug__:
    raise SystemExit("Run without Python optimization so assertions execute.")
import numpy as np, sympy as s
from scipy.integrate import quad
import matplotlib.pyplot as plt
from itertools import product
I=s.I
def M(t):
 x,y,z=t
 return s.Matrix([[z,x-I*y],[x+I*y,-z]])
n,a,b=[s.Matrix(s.symbols(k+'1:4',real=True)) for k in 'nab']
P=lambda n:(s.eye(2)-M(n))/2
D=lambda a:-M(a)/2
Q=s.expand(s.trace(P(n)*D(a)*D(b)))
assert s.expand(4*Q-a.dot(b)+I*n.dot(a.cross(b)))==0
assert s.expand(2*s.trace(P(n)*P(a))-1-n.dot(a))==0
assert s.expand(4*s.im(s.expand(s.trace(P(n)*P(a)*P(b))))+n.dot(a.cross(b)))==0
print('Exact Pauli tensor, pair overlap and oriented triple passed')
def height(z,fold):
 if z==0:return 0.,0.
 e=np.exp(1-1/z**2)
 sign=-1 if fold and z<0 else 1
 return sign*z*e,sign*e*(1+2/z**2)
for f in [False,True]:
 print('Fold',f)
 for lo,hi in ((0,1),(-1,0)):
  v,err=quad(lambda z:height(z,f)[1]/2,lo,hi,epsabs=1e-13,epsrel=1e-13)
  print('hemisphere',lo,hi,v,'estimated quadrature error',err)
  assert abs(v-(-.5 if f and lo<0 else .5))<1e-12
def unit(z,phi,f):
 h=height(z,f)[0];r=np.sqrt(1-h*h)
 return np.array([r*np.cos(phi),r*np.sin(phi),h])
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def proj(z,p,f):return (np.eye(2)-np.einsum('i,ijk->jk',unit(z,p,f),S))/2
tr=np.trace
def geom(z,p,f):
 d=1e-5
 t=(proj(z-d,p,f)-proj(z+d,p,f))/(2*d)
 r=(proj(z,p+d,f)-proj(z,p-d,f))/(2*d)
 q=np.array([[tr(proj(z,p,f)@x@y) for y in [t,r]] for x in [t,r]])
 return q.real,-2*q[0,1].imag
err=[0.,0.]
for z,p in product(np.linspace(-.97,.97,99),[0,.5,1.2,3.7]):
 g,w=geom(z,p,False);gg,ww=geom(z,p,True)
 err[0]=max(err[0],np.max(abs(g-gg)))
 err[1]=max(err[1],abs(w-height(z,0)[1]/2),abs(ww-height(z,1)[1]/2))
print('396 points, max metric discrepancy, curvature error',err)
assert err[0]<1e-10 and err[1]<1e-7
for f in [0,1]:
 pair=tr(proj(1,0,f)@proj(-1,0,f)).real
 triple=tr(proj(0,0,f)@proj(0,np.pi/2,f)@proj(-1,0,f)).imag
 print('fold',f,'pole overlap',pair,'imaginary triple',triple)
 assert pair==f and abs(triple-(1-2*f)/4)<1e-12
# Piecewise analytic control. Reflect only the negative half of z^3.
for z in [-.8,.8]:
 assert (3*z*z)**2==(3*z*abs(z))**2
# A closed triangulation of latitude rings using only projector traces.
def mesh(f,N):
 poles=[proj(1,0,f),proj(-1,0,f)]
 rows=[np.array([proj(np.cos(t),p,f) for p in np.arange(2*N)*np.pi/N]) for t in np.arange(1,N)*np.pi/N]
 A=[np.broadcast_to(poles[0],rows[0].shape),*rows,np.broadcast_to(poles[-1],rows[0].shape)]
 angles=[];minimum=1
 for x,y in zip(A,A[1:]):
  u,v=np.roll(x,-1,axis=0),np.roll(y,-1,axis=0)
  for a,b,c in [(x,y,v),(x,v,u)]:
   tri=np.trace(a@b@c,axis1=1,axis2=2)
   minimum=min(minimum,min(abs(tri)))
   angles.extend(-np.angle(tri))
 return sum(angles)/(2*np.pi),minimum
for N in (6,12,24,48):
 for f in (0,1):
  c,m=mesh(f,N)
  print('triangle mesh',N,2*N,'fold',f,'flux',c,'min triangle modulus',m)
  assert m>.1 and abs(c-1+f)<1e-11
t=np.linspace(0,np.pi,801);z=np.cos(t);z[400]=0.
fig,ax=plt.subplots(3,1,figsize=(9,8),sharex=True)
fig.subplots_adjust(top=.86,bottom=.11,left=.13,right=.94,hspace=.33)
fig.text(.08,.94,'Same local metric. Different total flux.',size=21,weight='bold',color='#173550')
fig.text(.08,.898,'Lower Pauli band   /   fixed energy gap 2   /   north to south',size=12,color='#486072')
for f,col,label in [(0,'#056d88','Through'),(1,'#bc4b19','Folded')]:
 h,hp=np.array([height(i,f) for i in z]).T
 for j,v in enumerate([h,hp*np.sin(t)/2,(1-h)/2]):
  ax[j].plot(t,v,c=col,lw=3 if not f else 2.3,ls='--' if f else '-',label=label)
for a,name in zip(ax,['Height on the image sphere','Signed curvature per unit polar angle','Cumulative normalized flux']):
 a.set_title(name,loc='left',size=12,color='#173550',weight='bold')
 a.spines[:].set_visible(False);a.grid(color='#dee6eb');a.set_axisbelow(True);a.set_xlim(0,np.pi)
 a.tick_params(length=0,pad=6);a.axhline(0,c='#879eaa',lw=.7)
ax[0].legend(frameon=False,ncol=2,loc='lower left')
ax[2].set_xticks([0,np.pi/2,np.pi],['North pole','Equator','South pole'])
for y,col in [(1,'#056d88'),(0,'#bc4b19')]:ax[2].text(np.pi+.04,y,str(y),color=col,weight='bold',va='center',size=14)
fig.savefig('Fold.png',dpi=165)
# Real analytic approximation, compare in a round orthonormal frame.
for e in (.1,.01,.001,.0001):
 z=np.linspace(-.99999,.99999,100001)
 u=z*z+e
 E=np.exp(1-(1+e)/u)
 Ep=E*2*z*(1+e)/u**2
 def metric(h,d):
  b=(1-h*h)/(1-z*z)
  return np.array([d*d/b,b])/4
 A=metric(z*E,E+z*Ep)
 B=metric(np.sqrt(u/(1+e))*E,(z/u*E+Ep)*np.sqrt(u/(1+e)))
 print('analytic epsilon',e,'sampled metric difference',np.max(abs(A-B)))
# Polynomial through-map and analytic fold. Exact uniform bound.
z,e=s.symbols('z e',positive=True)
A=z**3
B=s.sqrt((z**6+e)/(1+e))
def frame(x):
 return s.diff(x,z)**2*(1-z*z)/(4*(1-x*x)),(1-x*x)/(4*(1-z*z))
dt,dp=[s.factor(a-b) for a,b in zip(frame(A),frame(B))]
assert s.simplify(dt-9*z**4*e/(4*(1+z*z+z**4)*(z**6+e)))==0
assert s.simplify(dp-e*(1+z*z+z**4)/(4*(1+e)))==0
print('Exact analytic metric differences',dt,dp)
