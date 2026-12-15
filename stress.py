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


    def test_full_potential_normal_forces(self):
        # Three unequal sites, signed complex data and directed unequal weights.
        psi = [[0j, 0j, u] for u in [0.7j, 0.3-0.4j, -1]]
        chi = [[18, 2j, 0j], [2+1j, 18j, 0j], [12, -15j, 0j]]
        def energy():
            total = 0
            for x, y in zip(chi, psi):
                a, b = norm2(x), norm2(y)
                total += (a-361)**6/(4*19**8) + a*b/2 + b*b/4
            for i, j, w in [(0, 1, 2), (2, 0, 1), (1, 2, 2), (0, 2, 1)]:
                wi, wj = wedge(chi[i], psi[i]), wedge(chi[j], psi[j])
                total += w/2 * (norm2([a-b for a,b in zip(wi,wj)])/361 +
                                norm2([a-b for a,b in zip(chi[i],chi[j])]))
            return total
        for site in range(3):
            for v, k in [(psi, 0), (psi, 1), (chi, 2)]:
                for d in (0.001, 0.001j):
                    v[site][k] = d
                    plus = energy()
                    v[site][k] = -d
                    minus = energy()
                    v[site][k] = 0j
                    self.assertAlmostEqual(plus, minus, places=10)
        # In-plane derivative must remain detectable.
        chi[0][0] = 18.001
        plus = energy()
        chi[0][0] = 17.999
        self.assertGreater(abs(plus - energy()), 0.001)

    def test_radial_angular_split(self):
        zm, z = (0.6, 0.8j), (0.8j, -0.6)
        a, rm, r, h = (1+3j, -2j), 18.9, 19.1, 0.05
        x = [2*r*c-rm*m+h*h*f for c,m,f in zip(z,zm,a)]
        rp = sqrt(norm2(x))
        zp = [c/rp for c in x]
        def dot(v):
            return overlap(z, v).real
        def tangent(v, i):
            return v[i]-dot(v)*z[i]
        self.assertAlmostEqual(rp-2*r+rm, h*h*dot(a)+rp*(1-dot(zp))+rm*(1-dot(zm)))
        for i in range(2):
            self.assertAlmostEqual(rp*tangent(zp,i)+rm*tangent(zm,i),h*h*tangent(a,i))

    def test_raw_connection(self):
        def sample(t):
            return 0.6*exp(2j*t), 0.8*exp(-3j*t)
        def transported(t):
            return overlap(sample(0),sample(t))*(2+1j+t)
        h = 1e-5
        rate = 0.36*2-0.64*3
        self.assertAlmostEqual((transported(h)-transported(-h))/(2*h),
                               1+1j*rate*(2+1j),places=8)

    def test_flat_nonzero_spring(self):
        signs = (1, 1, -1, 1)
        links = [signs[i]*signs[(i+1)%4] for i in range(4)]
        self.assertEqual(links[0]*links[1]*links[2]*links[3],1)
        self.assertEqual(sum((19*signs[i]-19*signs[(i+1)%4])**2/2 for i in range(4)),1444)


if __name__ == "__main__":
    main()
