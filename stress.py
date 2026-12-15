"""Independent numerical checks of conventions and counterexamples. No dependencies."""
from cmath import exp
from math import pi, sqrt
from random import Random
from unittest import TestCase, main


def overlap(p, q):
    return sum(a.conjugate() * b for a, b in zip(p, q))


def norm2(v):
    return sum(abs(z) ** 2 for z in v)


def wedge(x, y):
    return [x[i]*y[j] - x[j]*y[i] for i, j in ((0, 1), (0, 2), (1, 2))]


class GaugeTests(TestCase):
    def test_native(self):
        rng = Random(19)
        def scalar():
            return complex(rng.uniform(-2, 2), rng.uniform(-2, 2))

        def frame():
            a = (scalar(), scalar())
            return tuple(z / sqrt(norm2(a)) for z in a)

        for _ in range(256):
            p, q = frame(), frame()
            u, v = scalar(), scalar()
            z = overlap(p, q)
            a = wedge([19*p[0], 19*p[1], 0], [0, 0, u])
            b = wedge([19*q[0], 19*q[1], 0], [0, 0, v])
            actual = norm2([x-y for x, y in zip(a, b)]) / 19**2
            expected = abs(u)**2 + abs(v)**2 - 2*(u.conjugate()*z*v).real
            self.assertAlmostEqual(actual, expected, places=11)
            self.assertAlmostEqual(abs(z)**2 + abs(p[0]*q[1]-p[1]*q[0])**2, 1)
            g, h = exp(1j*scalar().real), exp(1j*scalar().real)
            changed = overlap([g*x for x in p], [h*y for y in q])
            self.assertAlmostEqual(changed, g.conjugate()*z*h)

    def test_normalization_changes_energy(self):
        p, q = (1, 0), (0.6, 0.8)
        z = overlap(p, q)
        self.assertAlmostEqual(2 - 2*z.real, 0.8)
        self.assertEqual(2 - 2*(z/abs(z)).real, 0)
        self.assertEqual(overlap(p, (0, 1)), 0)

    def test_loop_orientation(self):
        a = [(1, 0), (0.6, 0.8), (0.6, 0.8j), (1, 0)]
        def loop(frames):
            result = 1
            for p, q in zip(frames, frames[1:] + frames[:1]):
                z = overlap(p, q)
                result *= z/abs(z)
            return result
        self.assertAlmostEqual(loop(a), (9+16j)/sqrt(337))
        self.assertAlmostEqual(loop(a[::-1]), loop(a).conjugate())

    def test_shared_source_sign(self):
        rows = [(1+2j, 2-1j, 0.7), (-1j, 3j+1, -0.4)]
        def energy(t):
            return sum(abs(exp(-1j*k*t)*w-u)**2 for u, w, k in rows)
        d = sum(2*k*(w.real*u.imag-w.imag*u.real) for u, w, k in rows)
        self.assertAlmostEqual((energy(1e-5)-energy(-1e-5))/2e-5, d, places=7)

    def test_phase_ambiguity(self):
        q, h, field = 0.7, 0.5, 1.3
        def phase(charge, f):
            return exp(-1j*charge*h*h*f)
        self.assertAlmostEqual(phase(q, field), phase(q, field+2*pi/(q*h*h)))
        self.assertAlmostEqual(phase(q, field), phase(2*q, field/2))


if __name__ == "__main__":
    main()
