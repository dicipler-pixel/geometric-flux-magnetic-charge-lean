# SCRIPT: CKNOT-COMMON
# Shared helpers for the colour-and-knot tests (COLKNOT-A1, A2, B1, B2): vectorised CIE 1931 2 deg / D65 colour, element tracks, film reflection.
import sys, numpy as np, colour, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/votkp_research'); import ri_load
LAM=np.arange(380,781,5).astype(float)                     # nm, 81 samples
_sh=colour.SpectralShape(380,780,5)
_cm=colour.MSDS_CMFS['CIE 1931 2 Degree Standard Observer'].copy().align(_sh).values
_il=colour.SDS_ILLUMINANTS['D65'].copy().align(_sh).values
_k=100.0/np.sum(_il*_cm[:,1])
_W=colour.xy_to_XYZ(colour.CCS_ILLUMINANTS['CIE 1931 2 Degree Standard Observer']['D65'])
_M=(_il[:,None]*_cm)*_k                                    # (81,3)
def XYZ(R): return np.atleast_2d(R)@_M/100.0                # R: (..,81) reflectance 0..1 -> XYZ (white Y=1)
def Lab(R): return colour.XYZ_to_Lab(XYZ(R),colour.CCS_ILLUMINANTS['CIE 1931 2 Degree Standard Observer']['D65'])
def LCh(R):
    lab=Lab(R); C=np.hypot(lab[:,1],lab[:,2]); h=np.degrees(np.arctan2(lab[:,2],lab[:,1]))%360
    return lab[:,0],C,h
def check_against_colour():
    R=np.linspace(0.2,0.9,81)**2
    sd=colour.SpectralDistribution(dict(zip(LAM.astype(int),R)))
    a=colour.sd_to_XYZ(sd,colour.MSDS_CMFS['CIE 1931 2 Degree Standard Observer'],colour.SDS_ILLUMINANTS['D65'],shape=_sh)/100
    return np.abs(a-XYZ(R)[0]).max()
NONMETAL={'B','C','Ge','Se','Si','Te'}
def elements():
    S=ri_load.element_sets(); out={}
    for el,d in S.items():
        o=np.argsort(d['lam']); out[el]=np.interp(LAM/1000,d['lam'][o],d['n'][o])+1j*np.interp(LAM/1000,d['lam'][o],d['k'][o])
    return out
def smithG(N): return (1-N)/(1+N)
def hdist(G): return 2*np.arctanh(np.minimum(np.abs(G),1-1e-12))
def film_r(N,dnm,nf=1.5,lam=LAM):                           # complex reflection of air | film(nf, dnm) | substrate N
    r01=(1-nf)/(1+nf); r12=(nf-N)/(nf+N); e=np.exp(2j*(2*np.pi*nf*np.asarray(dnm)[...,None]/lam))
    return (r01+r12*e)/(1+r01*r12*e)
