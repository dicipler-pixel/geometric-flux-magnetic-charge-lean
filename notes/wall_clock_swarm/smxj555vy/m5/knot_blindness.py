"""Numerical companion to knot_blindness.lean.

This does not test an approximation to knot theory. It tests the inputs of the
advertised square-torus spectrum: the knot/CN label is deliberately accepted as
an argument but is not present in the formula. The Lean file proves the
corresponding statement for the entire infinite signed spectrum.
"""
import hashlib
import numpy as np

TWO_PI = 2.0 * np.pi


def labelled_spectrum(cn, alpha, beta, cutoff=6):
    modes = np.arange(-cutoff, cutoff + 1)
    m, n = np.meshgrid(modes, modes, indexing="ij")
    r = np.sqrt((m + alpha) ** 2 + (n + beta) ** 2)
    # Keep the + and - labels and mode ordering; do not sort.
    return np.stack((TWO_PI * r, -TWO_PI * r))


a, b = 0.173, -0.287
s3 = labelled_spectrum(3, a, b)
s4 = labelled_spectrum(4, a, b)
print(f"labelled arrays have shape {s3.shape}")
print("CN=3 vs CN=4, same holonomy: array_equal =", np.array_equal(s3, s4))
print("CN=3 vs CN=4, same holonomy: max |difference| =", np.max(np.abs(s3 - s4)))
print("spectrum sha256 =", hashlib.sha256(s3.tobytes()).hexdigest())

# Also compare corresponding continuously labelled branches on a closed,
# zero-avoiding holonomy loop. This is an equality test, not an SF calculation.
t = np.linspace(0.0, TWO_PI, 1001)
path_a = a + 0.1 * np.cos(t)
path_b = b + 0.1 * np.sin(t)
loop3 = np.stack([labelled_spectrum(3, x, y) for x, y in zip(path_a, path_b)])
loop4 = np.stack([labelled_spectrum(4, x, y) for x, y in zip(path_a, path_b)])
print("1001 samples on common holonomy loop: array_equal =", np.array_equal(loop3, loop4))

# The Origin's separate Spin^c meridian sign uses linking number, not CN.
# An oriented meridian of either knot has Lk=+1; with zero frame winding:
lk_meridian = 1
frame_winding = 0
phase3 = (-1) ** (frame_winding + lk_meridian)
phase4 = (-1) ** (frame_winding + lk_meridian)
print(f"Origin Spin^c meridian phases (3_1, 4_1) = ({phase3}, {phase4})")

# A control: the numerical function does respond to changed boundary data.
s3_changed = labelled_spectrum(3, a + 0.01, b)
print("control, alpha shifted by 0.01: array_equal =", np.array_equal(s3, s3_changed))
print("control max |difference| =", np.max(np.abs(s3 - s3_changed)))
