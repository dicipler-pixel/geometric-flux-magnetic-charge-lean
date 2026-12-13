# SPDX-License-Identifier: MIT
"""Cubic through map and folded map. Independent triangulation and mesh safety test."""
if not __debug__:
    raise SystemExit("Run without Python optimization so assertions execute.")
import numpy as np
def xyz(t,p):
 return np.stack([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)+0*p],axis=-1)
def degree(n,fold):
 t,p=np.meshgrid(np.linspace(0,np.pi,n+1),np.arange(2*n)*np.pi/n,indexing='ij')
 h=np.cos(t)**3
 if fold:h=abs(h)
 # Cubic folded control is only C2. L <= 3 from the frame formula.
 v=xyz(np.arccos(h),p)
 def tri(a,b,c):
  dot=lambda u,w:(u*w).sum(axis=-1)
  return 2*np.arctan2(dot(a,np.cross(b,c)),1+dot(a,b)+dot(b,c)+dot(c,a))
 a,b=v[:-1],v[1:];c,d=np.roll(b,-1,1),np.roll(a,-1,1)
 return (tri(a,b,c).sum()+tri(a,c,d).sum())/(4*np.pi)
for n in (8,12,16,32,64):
 bound=3*2*np.pi/n
 vals=[degree(n,f) for f in (False,True)]
 print(n,'certified' if bound<np.pi/2 else 'no certificate',*vals)
 if bound<np.pi/2:assert np.allclose(vals,[1,0],rtol=0,atol=1e-12)
