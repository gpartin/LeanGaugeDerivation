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


    def test_frame_rank(self):
        rng = Random(19)
        t = [complex(rng.random(), rng.random()) for _ in range(4)]
        def f(i, j):
            return 2*(t[i].conjugate()*t[j]).imag
        self.assertAlmostEqual(f(0,1)*f(2,3)-f(0,2)*f(1,3)+f(0,3)*f(1,2), 0)
        # A parallel nonzero electric and magnetic field violates this identity.
        self.assertNotEqual(1*1-0*0+0*0, 0)

    def test_c19_launch(self):
        from math import cos, sin, acos
        h = 1/19
        k = pi/2
        omega = acos(1-12*h*h*(1-cos(k)))
        for hand in (-1,1):
            def a(n,z):
                th = k*z-omega*n
                return (cos(th), hand*sin(th), sqrt(360))
            def e(n,z,j):
                return -(a(n+1,z)[j]-a(n,z)[j])/h
            def b(n,z,j):
                return (2*j-1)*(a(n,z+1)[1-j]-a(n,z)[1-j])
            self.assertAlmostEqual(b(0,0,1), -1)
            self.assertEqual(overlap(a(0,0), a(0,1)).imag, 0)
            for n in range(4):
                for z in range(-2,3):
                    self.assertAlmostEqual(norm2(a(n,z)),361)
                    for j in (0,1):
                        self.assertAlmostEqual((b(n+1,z,j)-b(n,z,j))/h,
                            (1-2*j)*(e(n,z+1,1-j)-e(n,z,1-j)))
                        self.assertAlmostEqual((e(n+1,z,j)-e(n,z,j))/h,
                            12*(2*j-1)*(b(n+1,z,1-j)-b(n+1,z-1,1-j)))

    def test_periodic_face_source(self):
        from itertools import product
        rng = Random(361)
        grid = list(product(range(3),repeat=3))
        offsets = [(d,3-sum(map(abs,d))) for d in product((-1,0,1),repeat=3)
                   if 1 <= sum(map(abs,d)) <= 2]
        def move(x,d):
            return tuple((a+b)%3 for a,b in zip(x,d))
        def shift(x,i,s):
            return move(x,tuple(s*(j==i) for j in range(3)))
        chi = {x:[complex(rng.uniform(-1,1),rng.uniform(-1,1)) + 19*(i==2)
                  for i in range(3)] for x in grid}
        psi = {x:[complex(rng.random(),rng.random()) for i in range(3)] for x in grid}
        def energy(x):
            a,b = norm2(chi[x]),norm2(psi[x])
            v = (a-361)**6/(4*19**8)+a*b/2+b*b/4
            spring = 0
            for d,w in offsets:
                y = move(x,d)
                v += w/361*norm2([z-t for z,t in zip(wedge(chi[x],psi[x]), wedge(chi[y],psi[y]))])
                spring += w*norm2([z-t for z,t in zip(chi[x],chi[y])])
            return v, v+spring
        def A(x,j):
            return chi[x][j].real
        def div(f,x):
            return sum(f(x,i)-f(shift(x,i,-1),i) for i in range(3))
        def B(x,i,j):
            return A(shift(x,i,1),j)-A(x,j)-A(shift(x,j,1),i)+A(x,i)
        def curl(x,j):
            return -sum(B(x,i,j)-B(shift(x,i,-1),i,j) for i in range(3))
        J,Edot = {},{}
        for x,j in product(grid,range(3)):
            orig = chi[x][j]
            h = 1e-5
            chi[x][j] = orig+h
            vp,fp = energy(x)
            chi[x][j] = orig-h
            vm,fm = energy(x)
            chi[x][j] = orig
            L19 = 2*sum(w*(A(move(x,d),j)-A(x,j)) for d,w in offsets)
            L = sum(A(shift(x,i,1),j)+A(shift(x,i,-1),j)-2*A(x,j) for i in range(3))
            J[x,j] = 12*(div(A,shift(x,j,1))-div(A,x))+L19-12*L-(vp-vm)/(2*h)
            Edot[x,j] = (fp-fm)/(2*h)
            self.assertAlmostEqual(Edot[x,j],12*curl(x,j)-J[x,j],delta=2e-6)
        for x in grid:
            self.assertAlmostEqual(div(lambda y,j: Edot[y,j]+J[y,j],x),0,delta=1e-5)

    def test_long_wave(self):
        from math import cos, sin
        from itertools import product
        offsets = [(d,3-sum(map(abs,d))) for d in product((-1,0,1),repeat=3)
                   if 1 <= sum(map(abs,d)) <= 2]
        k = (0.3,0.7,-0.8)
        def grad(t):
            return sum(w/2*(sin(t*sum(a*b for a,b in zip(k,d)))/t)**2 for d,w in offsets)
        def mismatch(t):
            return (2*sum(w*(cos(t*sum(a*b for a,b in zip(k,d)))-1) for d,w in offsets)
                    -24*sum(cos(t*q)-1 for q in k))/t**2
        self.assertAlmostEqual(grad(1e-4),6*norm2(k),places=6)
        self.assertAlmostEqual(mismatch(0.01)/mismatch(0.005),4,places=3)

    def test_matter_free_source(self):
        from itertools import product
        # At the origin only neighbors on the opposite z layer contribute.
        total = sum(2*(3-sum(map(abs,d)))*(-19-19)
                    for d in product((-1,0,1),repeat=3)
                    if d[2] and sum(map(abs,d)) <= 2)
        self.assertEqual(total,-912)

    def test_phase_work_and_link_current(self):
        # Deliberately asymmetric angles. A constant phase should cost zero.
        c = [[18+1j, 2, -0.5j], [2-1j, 18j, 1]]
        p = [[0.5, 1j, 2], [-0.4j, 2, 1+1j]]
        a,b,w = 0.7,-0.3,2
        x,y = [wedge(v,u) for v,u in zip(c,p)]
        def value(g,h):
            return w/(2*361)*norm2([h*v-g*u for u,v in zip(x,y)])
        def central(f):
            return (f(1e-5)-f(-1e-5))/2e-5
        j = -w/361*overlap(x,y).imag
        self.assertGreater(abs(j), 0.01)
        self.assertAlmostEqual(value(1,1),value(exp(1.7j),exp(1.7j)))
        self.assertAlmostEqual(central(lambda t:value(exp(1j*a*t),exp(1j*b*t))), (a-b)*j)
        self.assertAlmostEqual(central(lambda t:value(1,exp(-1j*t))),j)
        self.assertAlmostEqual(-w/361*overlap(y,x).imag,-j)

    def test_noether_update_and_diagonal_routes(self):
        from itertools import product
        rng = Random(7301)
        points = list(product(range(3),repeat=3))
        offsets = [(d,3-sum(map(abs,d))) for d in product((-1,0,1),repeat=3)
                   if 1 <= sum(map(abs,d)) <= 2]
        def xyz():
            return [complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(3)]
        chi = {x:xyz() for x in points}
        for x in points:
            chi[x][2] += 19
        p = {x:xyz() for x in points}
        prev = {x:xyz() for x in points}
        def move(x,d):
            return tuple((a+b)%3 for a,b in zip(x,d))
        def shift(x,i,s):
            return move(x,tuple(s*(j==i) for j in range(3)))
        def potential(x):
            r = norm2(p[x])
            v = norm2(chi[x])*r/2+r*r/4
            u = wedge(chi[x],p[x])
            for d,w in offsets:
                y = move(x,d)
                v += w/361*norm2([a-b for a,b in zip(u,wedge(chi[y],p[y]))])
            return v
        h = 0.01
        nextp = {}
        for x in points:
            grad = []
            for j in range(3):
                old = p[x][j]
                deriv = 0j
                for z in (1,1j):
                    p[x][j] = old+1e-5*z
                    upper = potential(x)
                    p[x][j] = old-1e-5*z
                    deriv += z*(upper-potential(x))/2e-5
                    p[x][j] = old
                grad.append(deriv)
            nextp[x] = [2*a-b-h*h*g for a,b,g in zip(p[x],prev[x],grad)]
        residual = {x:(overlap(p[x],nextp[x]).imag-overlap(prev[x],p[x]).imag)/h**2
                    for x in points}
        self.assertGreater(max(map(abs,residual.values())),1)
        self.assertAlmostEqual(sum(residual.values()),0,delta=2e-6)
        routes = []
        for order in ((0,1,2),(2,1,0),None):
            flow = {(x,i):0 for x in points for i in range(3)}
            for x in points:
                for d,w in offsets:
                    y = move(x,d)
                    j = -w/361*overlap(wedge(chi[x],p[x]),wedge(chi[y],p[y])).imag
                    pos = x
                    # With the third convention both orientations use the same path.
                    path = order if order is not None else ((0,1,2) if x<y else (2,1,0))
                    for i in path:
                        nxt = shift(pos,i,d[i])
                        flow[pos if d[i]>0 else nxt,i] += d[i]*j
                        pos = nxt
                    self.assertEqual(pos,y)
            for x in points:
                div = sum(flow[x,i]-flow[shift(x,i,-1),i] for i in range(3))
                self.assertAlmostEqual(div+residual[x],0,delta=2e-6)
            routes.append(flow)
        # A global order reversal only swaps the two paths on reciprocal C19.
        self.assertLess(max(abs(v-routes[1][k]) for k,v in routes[0].items()),1e-12)
        self.assertGreater(max(abs(v-routes[2][k]) for k,v in routes[0].items()),0.1)

    def test_matter_comparison(self):
        def site(r):
            return (r*r-361)**6/(4*19**8) + r*r/2 + 0.25
        reaction = -(site(19+1e-5)-site(19-1e-5))/2e-5
        self.assertAlmostEqual(reaction,-19)
        self.assertEqual(overlap([1],[1]).imag,0)
        self.assertEqual(overlap([-1j],[1]).imag,1)

    def test_conjugate_sources(self):
        chi = [[18+2j, 1j, -2], [1+3j, 17-2j, 1]]
        psi = [[1+2j, 0.3j, 2], [1j, -1, 0.3-0.4j]]
        def sources(sign):
            def reflect(row):
                return [complex(z.real, sign*z.imag) for z in row]
            a,b = map(reflect, chi)
            u,v = map(reflect, psi)
            x,y = wedge(a,u),wedge(b,v)
            def bond(t):
                z = wedge([a[0]+t, *a[1:]],u)
                return norm2([c-d for c,d in zip(z,y)])/361
            return (overlap(u,v).imag, -overlap(x,y).imag/361,
                    (bond(1e-5)-bond(-1e-5))/2e-5)
        q,j,d = sources(1)
        self.assertTrue(all(abs(x)>1e-4 for x in (q,j,d)))
        self.assertEqual(sources(-1),(-q,-j,d))

if __name__ == "__main__":
    main()
