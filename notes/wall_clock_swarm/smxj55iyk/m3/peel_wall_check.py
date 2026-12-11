#!/usr/bin/env python3
"""Independent exact/numerical checks for FluxCharge/PeelWall.lean.

Domain: real boosts require -1/2 < delta < 1/2; the one-sided spectral
projector used in PeelWall.lean is for sufficiently small delta > 0.
No repository file is modified.
"""
from pathlib import Path
import mpmath as mp
import sympy as sp

mp.mp.dps = 100

def w_closed(d):
    d = mp.mpf(d)
    g = mp.sqrt(mp.mpf(1)/2 + d)
    a = 1 - 2*g**2 - g**4
    den = (1-g**2)**2
    return mp.matrix([
        [a + 2j*g**2, -2*(1+1j)*g**3],
        [-2*(1-1j)*g**3, a - 2j*g**2],
    ]) / den

def w_boosts(d):
    d = mp.mpf(d)
    g = mp.sqrt(mp.mpf(1)/2 + d)
    sx = mp.matrix([[0, 1], [1, 0]])
    sy = mp.matrix([[0, -1j], [1j, 0]])
    eye = mp.eye(2)
    bx = (eye + g*sx) / mp.sqrt(1-g**2)
    by = (eye + g*sy) / mp.sqrt(1-g**2)
    return bx * by * bx**-1 * by**-1

def frob2(a):
    return sum(abs(x)**2 for x in a)

def maxabs(a):
    return max(abs(x) for x in a)

def unit_eigenvector(w, lam):
    # [b, lambda-a] is an eigenvector for [[a,b],[c,d]].
    v = mp.matrix([w[0,1], lam-w[0,0]])
    return v / mp.sqrt(sum(abs(x)**2 for x in v))

def spectral_data(d):
    d = mp.mpf(d)
    w = w_closed(d)
    tr = w[0,0] + w[1,1]
    disc = 128*d*(1+2*d)**2/(1-2*d)**4
    s = mp.sqrt(disc)  # delta > 0, hence real
    lp, lm = (tr+s)/2, (tr-s)/2
    vp, vm = unit_eigenvector(w, lp), unit_eigenvector(w, lm)
    c = abs((vp.H*vm)[0])
    kappa = mp.sqrt((1+c)/(1-c))
    pplus = (w-lm*mp.eye(2))/s
    f = frob2(pplus)
    c_from_f = mp.sqrt(1-1/f)
    kappa_from_p = (1+c_from_f)*mp.sqrt(f)
    f_exact = (1+2*d)/(2*d)
    c_exact = 1/mp.sqrt(1+2*d)
    kappa_exact = mp.sqrt((1+d+mp.sqrt(1+2*d))/d)
    gap_exact = 8*mp.sqrt(2*d)*(1+2*d)/(1-2*d)**2
    return dict(w=w, tr=tr, disc=disc, gap=s, lp=lp, lm=lm,
                c=c, kappa=kappa, pplus=pplus, f=f,
                c_from_f=c_from_f, kappa_from_p=kappa_from_p,
                f_exact=f_exact, c_exact=c_exact, kappa_exact=kappa_exact,
                gap_exact=gap_exact)

def symbolic_checks():
    d = sp.symbols('delta', real=True)
    g = sp.sqrt(sp.Rational(1,2)+d)
    a = 1-2*g**2-g**4
    den = (1-g**2)**2
    i = sp.I
    w = sp.Matrix([[a+2*i*g**2, -2*(1+i)*g**3],
                   [-2*(1-i)*g**3, a-2*i*g**2]])/den
    tr = sp.factor(sp.simplify(sp.expand_complex(w.trace())))
    det = sp.simplify(sp.expand_complex(w.det()))
    expected_tr = -2-32*d/(1-2*d)**2
    expected_disc = 128*d*(1+2*d)**2/(1-2*d)**4
    n0 = sp.simplify(w.subs(d,0)+sp.eye(2))
    print('=== exact symbolic identities ===')
    print('a(delta) =', sp.expand(a))
    print('denominator =', sp.expand(den))
    print('trace raw =', tr)
    print('trace - alternative =', sp.simplify(tr-expected_tr))
    print('det =', det)
    det_n = sp.factor(sp.simplify(sp.expand_complex((w+sp.eye(2)).det())))
    print('det(W+I) =', det_n, '; residual from tr+2 =',
          sp.simplify(det_n-(-32*d/(1-2*d)**2)))
    print('discriminant - expected =',
          sp.simplify(sp.expand_complex(tr**2-4*det)-expected_disc))
    print('W(0) =', sp.simplify(w.subs(d,0)))
    print('N = W(0)+I =', n0)
    print('N^2 =', sp.simplify(n0**2))
    print('||N||_F^2 =', sp.simplify(sum(sp.expand_complex(sp.Abs(x))**2 for x in n0)))
    eig0 = sp.simplify(w.subs(d,0)).eigenvals()
    print('eigenvalues W(0), algebraic multiplicities =', eig0)
    print('rank N =', n0.rank(), '; geometric multiplicity of -1 =', 2-n0.rank())
    # For [[p+iq,b],[c,p-iq]] with det 1 and real spectral gap s,
    # the centred matrix P+ numerator has squared Frobenius norm
    # D/2 + 2(q^2+|b|^2), since |b|^2=|c|^2=r here.
    q = sp.simplify(2*g**2/den)
    r = sp.simplify(8*g**6/den**2)
    q_er = sp.simplify(q-4*(1+2*d)/(1-2*d)**2)
    r_er = sp.simplify(r-16*(1+2*d)**3/(1-2*d)**4)
    f_exact = sp.simplify(sp.Rational(1,2)+2*(q**2+r)/expected_disc)
    c2_exact = sp.simplify(1-1/f_exact)
    print('q and r residuals =', q_er, ',', r_er)
    print('||P+||_F^2 exact =', sp.factor(f_exact),
          '; residual from (1+2d)/(2d) =',
          sp.simplify(f_exact-(1+2*d)/(2*d)))
    print('c^2 = 1-1/F =', c2_exact,
          '; residual from 1/(1+2d) =', sp.simplify(c2_exact-1/(1+2*d)))
    u = sp.sqrt(1+2*d)
    k2 = (u+1)/(u-1)
    k2_expected = (1+d+u)/d
    print('kappa^2 residual =', sp.simplify(k2-k2_expected))

def numerical_checks():
    print('\n=== direct boost product vs closed-form W ===')
    for d in ['-0.25', '-0.01', '0', '0.01', '0.25']:
        error = maxabs(w_boosts(d)-w_closed(d))
        det = mp.det(w_closed(d))
        disc_expected = 128*mp.mpf(d)*(1+2*mp.mpf(d))**2/(1-2*mp.mpf(d))**4
        tr = mp.re((w_closed(d)[0,0]+w_closed(d)[1,1]))
        print(f'delta={d:>6}: |Bx By Bx^-1 By^-1 - W|_max={mp.nstr(error,4)}, '
              f'|det-1|={mp.nstr(abs(det-1),4)}, '
              f'trace residual={mp.nstr(abs(tr-(-2-32*mp.mpf(d)/(1-2*mp.mpf(d))**2)),4)}, '
              f'disc sign={mp.sign(disc_expected)}')

    print('\n=== one-sided spectral projector / eigenvector conditioning ===')
    print('kappa(V) uses columns of unit Euclidean right eigenvectors; c=|<v+,v->|.')
    print('delta        gap/sqrt(delta)   delta*||P+||_F^2   sqrt(delta)*||P+||_F   '
          'sqrt(delta)*kappa   |c-c(F)|   |kappa-kappa(P)|')
    for k in [2, 4, 6, 8, 12, 20, 40]:
        d = mp.mpf(10)**(-k)
        z = spectral_data(d)
        rd = mp.sqrt(d)
        vals = [z['gap']/rd, d*z['f'], rd*mp.sqrt(z['f']), rd*z['kappa'],
                abs(z['c']-z['c_from_f']), abs(z['kappa']-z['kappa_from_p'])]
        print(f'1e-{k:<2}       ' + '   '.join(mp.nstr(v, 12) for v in vals))
    print('max exact residuals: |F-(1+2d)/(2d)|, |c-(1+2d)^(-1/2)|,', end=' ')
    print('|kappa-sqrt((1+d+sqrt(1+2d))/d)|, |gap-gap_exact|')
    for attr in ['f', 'c', 'kappa', 'gap']:
        errs = []
        for k in [2, 4, 6, 8, 12, 20, 40]:
            z = spectral_data(mp.mpf(10)**(-k))
            errs.append(abs(z[attr]-z[attr+'_exact']))
        print(attr, mp.nstr(max(errs), 6), end='; ')
    print()
    print('expected limits: 8*sqrt(2), 1/2, 1/sqrt(2), sqrt(2), 0, 0 =',
          ', '.join(mp.nstr(v,15) for v in [8*mp.sqrt(2), mp.mpf(1)/2,
                  1/mp.sqrt(2), mp.sqrt(2), 0, 0]))

    print('\n=== spectral idempotence check at delta=1e-4 ===')
    z = spectral_data('1e-4')
    print('|P+^2-P+|_max =', mp.nstr(maxabs(z['pplus']**2-z['pplus']),6))
    print('|P+ + P- - I|_max =',
          mp.nstr(maxabs(z['pplus']+(z['lp']*mp.eye(2)-z['w'])/z['gap']-mp.eye(2)),6))
    print('lambda+*lambda- =', mp.nstr(z['lp']*z['lm'],20))
    print('At delta=0 no two rank-one +/- spectral projectors exist: '
          'alg. multiplicity 2, geometric multiplicity 1.')
    print('||W(0)+I||_F = 8; this is the nilpotent, NOT ||P+(0)||_F.')

if __name__ == '__main__':
    symbolic_checks()
    numerical_checks()
