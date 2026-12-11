"""Numerical checks for the wall-clock measurement model.

A two-arm interferometer has detector record
    I(t) = A + B*cos(phi(t) + phi0).
A static AB phase therefore gives no time-frequency line.  If a closed
transport path makes one lap in L/v seconds and advances the observable phase
by 2*pi*q per lap, then phi(t)=2*pi*q*(v/L)*t and I has positive Fourier
frequency abs(q)*v/L.  This is a model of an observable phase, not a derivation
of such a coupling from spectral flow.
"""
from __future__ import annotations

import math
import numpy as np
import sympy as sp


def record(A: float, B: float, phi0: float, q: int, v: float, L: float,
           t: np.ndarray) -> np.ndarray:
    """Driven record; q=0 includes every static-phase record (phi0 arbitrary)."""
    phase = 2.0 * np.pi * q * (v / L) * t + phi0
    return A + B * np.cos(phase)


def positive_fft_peaks(y: np.ndarray, dt: float, nkeep: int = 4):
    """Return the largest positive-frequency Fourier amplitudes (no window).

    Records below contain integer numbers of cycles, so no window is required.
    """
    y = np.asarray(y, dtype=float)
    n = y.size
    spectrum = np.fft.rfft(y - y.mean()) / n
    freq = np.fft.rfftfreq(n, dt)
    # Cosine has two-sided amplitudes B/2, hence positive-line amplitude 2|FFT|.
    amplitude = 2.0 * np.abs(spectrum)
    amplitude[0] = 0.0
    order = np.argsort(amplitude)[::-1][:nkeep]
    return [(float(freq[j]), float(amplitude[j])) for j in order]


def main() -> None:
    print("SYMBOLIC CN RATIOS")
    k = sp.symbols("k", positive=True)
    ratio = sp.simplify(k ** (sp.Rational(4, 2)) / k ** (sp.Rational(3, 2)))
    print("k^(4/2)/k^(3/2) =", ratio)
    print("k=3 ratio =", sp.sqrt(3), "=", sp.N(sp.sqrt(3), 16))
    print("complete Origin chain k=3*9=27 ratio =", sp.sqrt(27), "=",
          sp.N(sp.sqrt(27), 16))
    print("if f3=14.14 Hz: k=3 gives f4 =", 14.14 * math.sqrt(3),
          "Hz; k=27 gives f4 =", 14.14 * math.sqrt(27), "Hz")

    print("\nSTATIC OPEN OR CLOSED DC INTERFEROMETER")
    fs = 32.0
    dt = 1.0 / fs
    n = 4096
    t = np.arange(n) * dt
    # q=0 leaves phi0 constant.  Geometry and winding do not create time in I(t).
    for label, phi0 in [("open-static", 0.37), ("closed-static", 2.11)]:
        y = record(0.8, 0.3, phi0, 0, 4.0, 16.0, t)
        peaks = positive_fft_peaks(y, dt)
        max_non_dc = max(a for _, a in peaks)
        print(label, "mean=", float(y.mean()), "max positive amplitude=", max_non_dc)
        assert np.allclose(y, y[0], rtol=0.0, atol=1e-15)
        assert max_non_dc < 1e-14

    print("\nDRIVEN CLOSED PATH: line = |q|*v/L")
    v = 4.0
    for q in [1, -1, 2]:
        for L in [8.0, 16.0, 32.0]:
            y = record(0.8, 0.3, 0.37, q, v, L, t)
            peaks = positive_fft_peaks(y, dt)
            f_peak, amplitude = peaks[0]
            predicted = abs(q) * v / L
            print(f"q={q:2d} L={L:4.1f}: FFT {f_peak:.6f} Hz; "
                  f"predicted {predicted:.6f} Hz; amplitude {amplitude:.12f}")
            assert abs(f_peak - predicted) < 1e-12
            assert abs(amplitude - 0.3) < 1e-12

    print("\nSIZE TEST, SAME q AND v: doubling L halves the frequency")
    for q in [1, 3]:
        f_short = abs(q) * v / 8.0
        f_long = abs(q) * v / 16.0
        print(f"q={q}: {f_short}/{f_long} = {f_short/f_long}")
        assert f_short / f_long == 2.0

    print("\nKNOT-RATIO FORMULAS (fixed L,v)")
    print("event-count law: f4/f3 = N4/N3, N=sum_j |Delta n_j|")
    print("phase/SF law:    f4/f3 = |q4/q3|, q=sum_j Delta n_j")
    print("minimal identical 1D pumps q3=q4=1: ratio =", abs(1/1))
    print("signed cancellation example: Delta n=(-1,+1,+1): N=3, q=1")
    signed = [-1, 1, 1]
    assert sum(abs(x) for x in signed) == 3 and sum(signed) == 1
    print("all-crossings-opposite example: Delta n=(-1,+1): N=2, q=0")
    signed = [-1, 1]
    assert sum(abs(x) for x in signed) == 2 and sum(signed) == 0

    print("\nMEAN EVENT RATE IS NOT NECESSARILY A LINE FREQUENCY")
    # Period T=1: impulses at tau=0 and tau=T/4.  Fourier exponential
    # coefficient at ell/T is (1/T) sum_tau exp(-2*pi*i*ell*tau/T).
    offsets = [sp.Integer(0), sp.Rational(1, 4)]
    print("events/lap at offsets", offsets, "; mean event rate = 2/T")
    for ell in range(5):
        coeff = sp.simplify(sum(sp.exp(-2 * sp.pi * sp.I * ell * tau)
                                for tau in offsets))
        print(f"harmonic ell={ell}: T*c_ell =", coeff)
        if ell == 2:
            assert coeff == 0
    print("Thus mean rate 2/T coexists with zero Fourier coefficient at 2/T;")
    print("nonzero lines occur at 1/T, 3/T, 4/T instead (within ell=1..4).")

    print("\nALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
