# The Dirac cube, local frames and the gauge-field question

## Research paper

Greg D. Partin (2026). *Two conserved currents on the C19 lattice: Matter phase and the effective Maxwell source*. Zenodo. [DOI 10.5281/zenodo.25253249](https://doi.org/10.5281/zenodo.25253249). [Download paper (PDF)](paper/two-currents.pdf).

The paper records the native matter-phase and effective face-source comparison at upstream commit e48eb1187de34bd8cd3a44634bce118365b20ee6 (merged into the existing Dirac project by [LeanPool PR #1376](https://github.com/LeanPool/lean-pool/pull/1376)). It does not identify physical electric charge.

The archived paper is reproduced unchanged under its [paper-specific license](paper/NOTICE.md). The repository code retains its own license.

**What does the original action supply?** On a specified polarized family the
original C19 wedge energy contains a complex overlap. Its magnitude can vanish.
Normalizing the overlap on nonzero edges gives an example with a nontrivial
loop phase. Direct frame changes cancel around every loop.

The component subspace survives position Verlet when the length of χ is
allowed to change. The raw overlap produces an infinitesimal phase term
on smooth unit-frame paths. Even all projected square phases together
cannot reconstruct the native potential. [Read the derivation](DYNAMICS.md).

[C19 face fields and the gauge question](FACE_FIELDS.md) gives a separate
calculation starting at the native action. It recovers the transverse
vacuum action density and derives exact finite-grid equations with a
conserved effective source. That source can survive at zero matter.
The earlier noncompact link calculation in section 6 assumes an added
field action. Identifying a physical electric current and charge remains open. See the [adversarial checks](RED_TEAM.md).

[Noether current and the Maxwell source](NOETHER.md) derives a separately
conserved matter charge and compares the two prescriptions on the same
states. Their opposite behavior under complex conjugation excludes a
universal nonzero proportionality. The uniform neutral example also
rules out matching all currents by restricting only the total charge.

## What the release establishes

The native matter phase symmetry gives a conserved current. Reading the
real χ components as face amplitudes gives a second conserved source.
At a fixed nonzero scale they cannot agree on all native states.
Conjugation reverses the first and preserves the second. On a closed
periodic grid a nonzero total matter charge is a separate obstruction.
The results leave the physical identification of electric charge open.

## Operational charge extension

`LeanGauge/OperationalCharge.lean` packages the native phase charge as an
explicit regional detector readout. It proves the exact finite-region balance
between charge change and the measured outward flux, together with the closed-
detector conservation law. This strengthens the operational interface without
claiming that the readout is SI electric charge or adding a gauge field.

The original C19 light-wave calculation uses a transverse vacuum launch.
The [comparison](FACE_FIELDS.md) records the exact LeanPool revision,
the different preparations and the role of each added assumption.

## Shared dynamics

C19Core.Step supplies the unrestricted coordinate probes, force, acceleration
and centered step. C19Core.MatterCharge now supplies the native matter phase
current, local continuity and total conservation. LeanGauge retains the gauge
response comparisons and phase-symmetry interpretation. The charge theorem
names and statements are unchanged for existing consumers.

## How this builds on LeanDiracDerivation

Lake fetches the [pinned source](https://github.com/gpartin/LeanDiracDerivation/tree/88320fa6e5e5be5f8333c09e674867fc4c8947a1).
The imported substrate is the sixth-power action with a χ spring. We use
its actual definitions of the fields, wedge, bonds and C19 potential.
`identity_variation` applies the imported `substrate_potential_hasDerivAt`
to recover the same directional derivative for every identity-link state.
Separately, the free cube's classification supplies the geometry below.
Identifying a native polarization with a dynamical free spinor would require
another theorem.

## 1. Hopf bundle of the actual Dirac coordinates

[Hopf](LeanGauge/Hopf.lean) identifies Mathlib's real quaternions with the
four Dirac coordinates in order (Id, A, K, AK). In particular K is the second
imaginary axis. `coords_mul`, `length_coords` and `rep_mul` prove compatibility
with the existing product, norm and cube action. For a unit quaternion q, put

    π(q) = q K q⁻¹.

`hopf_image` reaches every complex structure that commutes with all four free
generators. By `hopf_fiber`, π(p) = π(q) precisely when p⁻¹q is a unit in
the plane of 1 and K. Its coordinates are (a,0,c,0) with a² + c² = 1.
The total space has four real coordinates of unit length. The base has three
imaginary coordinates of unit length by `base_iff` and the Dirac square law.

[Charts](LeanGauge/Charts.lean) proves continuity and supplies two open patches.
At J use the nonzero vector r − JrK, normalized, with r = 1 or r = A.
The two patches cover the sphere. The map `chart` is a Lean homeomorphism
on each patch to the base patch times the phase circle. Its first component
is projection by definition.

[Nontrivial](LeanGauge/Nontrivial.lean) proves `no_section`. A hypothetical
continuous choice of representative would give a nonvanishing complex function
on a filled disk whose values at opposite boundary points have opposite sign.
A continuous logarithm on the parameter plane and the intermediate value
theorem rule this out. This is the classical Hopf obstruction realized in this
cube representation. A choice at finitely many sites remains possible.

## 2–4. Local choices, transport and holonomy

[Frames](LeanGauge/Frames.lean) lifts any site assignment of compatible J
values. For a map from site x to site y, the exact comparison is

    T(y←x) = q(y) q(x)⁻¹.

It preserves weight, intertwines the two J operators and respects the free
Hamiltonian. `classify_link` leaves a residual circle of possible link factors.
For the exact comparison `telescopes` reduces any finite path to its endpoints,
so `flat` gives identity for every closed walk. No smoothness, grid size or
boundary assumption is needed.

[Projected](LeanGauge/Projected.lean) tests a separate comparison rule.
For a link bringing y into the frame at x, take the real and K components of
star(q(x)) q(y) as a complex number z, then use z/|z|. This transforms by
endpoint phases. The rule is unitary only for z ≠ 0. `exceptional_pair`
exhibits a zero. `curved_square` takes the unit frames

    1, (3/5,4/5,0,0), (3/5,0,0,4/5), 1.

The middle overlap is (9 + 16i)/25. The other three are positive real.
The loop phase is (9 + 16i)/√337 and Lean proves its imaginary part is
positive. This is a concrete nonflat example under projection. Neither this
projection nor an independent dynamical link follows from the fiber alone.

## 5. What the original action permits

[Obstruction](LeanGauge/Obstruction.lean) and [C19Test](LeanGauge/C19Test.lean)
import the actual substrate definitions. Set χ = (19,0,0), Ψ = (0,±1,0) and
compare with the all-positive state. For the C19 site geometry in LeanDirac,

    ΔV = Σ over directed sign-crossing bonds e of 2 w(e).

On each crossing the wedge changes by magnitude 38. Its squared magnitude
times w/(2·19²) is 2w. The on-site and χ spring terms are unchanged.
One crossing suffices for strict positivity. With zero velocities the kinetic
term also vanishes. This falsifies invariance under arbitrary sitewise phases
of Ψ alone for neutral χ and unchanged comparisons. It does not rule out a
different symmetry, dynamical constraint, or an emergent low-energy theory.
The original complex fields and the free spinor coordinates are distinct.

[NativeOverlap](LeanGauge/NativeOverlap.lean) tests the unmodified interaction.
For unit quaternions p = (a,b,c,d), put Z(p) = (a+ic,b+id).
Choose χₓ = 19(Z₁(pₓ),Z₂(pₓ),0) and Ψₓ = (0,0,uₓ).
For a directed bond of weight w from x to y Lean proves

    z = Z(pₓ)† Z(pᵧ) = overlap(pₓ,pᵧ)
    V_wedge = w/2 ( |uₓ|² + |uᵧ|² − 2 Re(conj(uₓ) z uᵧ) )
    |z|² + |det[Z(pₓ),Z(pᵧ)]|² = 1.

The fixed radius is a restriction. Section 7 allows it to evolve. Replacing z by its phase can change the energy. Flipping both
fields at just one endpoint preserves the wedge but costs 722w in the
χ spring in the example `spring_gap`.

[Coupling](LeanGauge/Coupling.lean) replaces the wedge difference by
L(x,y) W(y) − W(x), where W = χ ∧ Ψ. If Ψ(x) changes by the unit g(x) and
L changes to g(x)L(x,y)/g(y), the full modified spatial potential is invariant.
L = 1 recovers the original potential. This is a statement about potential
energy. Time-dependent transformations require a temporal connection.

[Connection](LeanGauge/Connection.lean) checks a supplied link exp(−iqAh).
Here q denotes charge, A a real potential component and h the displacement.
Differentiation at h = 0 gives ∂ψ − iqAψ. A plane wave sees p − qA.
`minimal_symbol` expands that substitution in the audited Dirac Hamiltonian.
`temporal_covariance` checks the scalar term with V changing by −∂ₜs.
`flux` gives exp(−iqh²Fᵢⱼ) around a square for nonzero spacing. No numerical
charge, relation to the projected frame link, or interacting C19 spinor
reduction is inferred.

## 6. Conditional Maxwell sector

[Maxwell](LeanGauge/Maxwell.lean) adds a real, noncompact potential on
four-dimensional coordinate links with signature (+,−,−,−). It uses the
quadratic field energy with its Lorentzian action signs. This new sector
uses spacetime coordinate squares, distinct from the spatial C19 stencil.

    D⁺ᵢf(x) = (f(x+eᵢ) − f(x))/h
    D⁻ᵢf(x) = (f(x) − f(x−eᵢ))/h
    Fᵢⱼ = D⁺ᵢAⱼ − D⁺ⱼAᵢ
    Fⁱʲ = ηᵢηⱼ Fᵢⱼ

The forward cyclic sum of derivatives of F is exactly zero (Bianchi).
Vary one j-link by t. Its two incident i,j faces change by −t/h and +t/h,
as checked in [Continuity](LeanGauge/Continuity.lean). The varying part
of the action sums −ηᵢηⱼ/2 times the squares of both faces over i ≠ j and
subtracts the term t Jʲ. Differentiating at zero proves

    stationarity  ↔  Σᵢ D⁻ᵢ Fⁱʲ = Jʲ
    Σⱼ D⁻ⱼ Jʲ = 0.

[Source](LeanGauge/Source.lean) computes the response for one directed
matter bond. For a source component u and already transported target w,
the derivative of |exp(−ikt)w − u|² is
2k(Re(w) Im(u) − Im(w) Re(u)) at t = 0. Sum over the three wedge
components and apply the bond weight. `sourced_equation` identifies this
response with the source in a one-variable stationarity test. `shared_source`
sums the derivatives for any finite collection of affected directed bonds
with supplied signed rates. This calculation
does not assemble a full matter action or identify the electron current.

[SmoothLimit](LeanGauge/SmoothLimit.lean) proves a double mean-value
theorem for backward-forward rectangles. With positive spacing tending
to zero, exact samples on smooth coordinate slices, converging source
and stationarity at each resolution, `smooth_maxwell` yields at the point

    Σᵢ ηᵢηⱼ (∂ᵢ∂ᵢ Aⱼ − ∂ⱼ∂ᵢ Aᵢ) = Jʲ.

The mixed derivatives agree for a common C² potential. The formal input
records the needed slices and four sample equalities per rectangle.
This is a consistency and limit-passage theorem. It supplies no existence,
stability or convergence guarantee for arbitrary sequences of lattice solutions.

## 7–9. Variable radius, native phase and the energy obstruction

[Dynamic polarization](DYNAMICS.md) traces the full force to an invariant
component subspace, derives the coupled radial and orientation updates,
and separates the first-order connection from the field-energy question.

## Reproduction and sources

Install elan, Python 3 and Git. From a fresh clone run

    lake exe cache get
    python verify.py

The toolchain is Lean 4.36.0. The first command downloads Mathlib's
compiled cache. The verifier runs eighteen numerical stress tests, builds the
modules, audits the compiled declarations and checks [Audit.lean](Audit.lean).
Allowed foundations are propext, Classical.choice and Quot.sound.
The environment checker adapts the MIT-licensed Dirac checker.
See [third-party attribution](NOTICE.md).

* [LeanPool Dirac project at the accepted merge](https://github.com/LeanPool/lean-pool/tree/02593074f6a109133cbb527ced2c82579cc7e0b6/LeanPool/LatticeDiracDerivation)
* [Original quaternion classification and sources](https://github.com/gpartin/LeanDiracDerivation/pull/83)
* [Quaternion Hopf construction and local trivializations](https://web.stanford.edu/~bvchurch/assets/files/talks/Quaternions.pdf#page=12)
* [Gauge fields on a lattice, Methods of Contemporary Gauge Theory](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/315AC3335567F35AD0B821034B6756FC/stamped-9781009402057c6_99-122.pdf/gauge_fields_on_a_lattice.pdf)
* [Mathlib quaternion algebra](https://github.com/leanprover-community/mathlib4/blob/065356127b1dc0016f66b7283ce0ce2c4055aa55/Mathlib/Algebra/Quaternion.lean)

This research extension was developed with AI assistance under Greg Partin's direction.

[Support independent mathematical research](https://emergentphysicslab.com/sponsor)

## Independent graph-cohomology comparison

`LeanGauge.TauCetiHolonomy` maps each nonzero actual projected quaternion overlap to Mathlib's `Circle`. On a supplied simple graph whose darts have nonzero overlaps, reversing the ordered pair inverts the link, so these links form a genuine `SimpleGraph.oneCochains Circle` of the independently implemented Tau Ceti graph-cohomology library. The order convention is the source/target label pair of the overlap, although the native projected overlap transports the second frame toward the first.

Native right frame phases multiply this cochain by Tau Ceti's vertex coboundary, preserving its `FirstCohomology` class and all closed-walk holonomies. The three nonidentity links of the existing curved square give a concrete closed walk with nonidentity holonomy; the independent holonomy criterion then proves its graph cohomology class nontrivial. This is an exact projected U(1) link/readout result on nondegenerate edges, not full local gauge symmetry of the raw action, arbitrary placement on zero-overlap edges, non-Abelian gauge dynamics, or experimental validation. The independent existing Physlib comparison remains unchanged.

Independent source: Tau Ceti's `Combinatorics.SimpleGraph.Cohomology.Holonomy`, pin `8da081f38942c3b2b4930ac863f772106d6ef9d8`, with identical existing Mathlib/dependency closure `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`. Native endpoints reuse the existing `LeanGauge.Projected` theorems rather than assuming a separate link law.
