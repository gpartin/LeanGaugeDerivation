# Two ways to read a field from χ

The accepted C19 light result survives the audit. There is a second,
distinct way to build a connection using a unit complex pair. The two
constructions measure different quantities on the accepted launch.

## Reference calculation

Checked against LeanPool main at
[d68a429](https://github.com/LeanPool/lean-pool/tree/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors).
The references below point to that snapshot. The new code uses the pinned
Dirac substrate in this repository. This is a source comparison and an
independent derivation in Lean. No cross-project equivalence theorem is assumed.

* [V37Substrate](https://github.com/LeanPool/lean-pool/blob/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors/V37Substrate.lean) and [Stage 1 equations](https://github.com/LeanPool/lean-pool/blob/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors/Stage1/Equations.lean) give the sixth-power well, reciprocal directed bonds and stationarity.
* [Corkscrew](https://github.com/LeanPool/lean-pool/blob/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors/Corkscrew.lean) and [ApprovedLight](https://github.com/LeanPool/lean-pool/blob/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors/ApprovedLight.lean) specify Ψ = 0 and χ = (cos θ, ±sin θ, √360), with squared length 361. The reference pitch is π/2 and the time step is 1/19.
* [CorkscrewMaxwell](https://github.com/LeanPool/lean-pool/blob/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.lean) proves the native launch and both curls and divergences in `vacuum_maxwell`. Its `measured_fields` and `continuum_maxwell` use the refining dispersion branch at a fixed macroscopic phase. The native speed is √12.

The face prescription takes E from minus the time difference of χ and B
from its spatial curl. The constant third component drops out. The launch
has B₁ = −1 at its reference site and time, using zero-based indices.
By contrast all three entries are real, so Im(χ†∂χ) vanishes. The first
two entries alone are also real. A phase readout cannot be substituted
for these face measurements on the same data.

## 1. Curvature and its restriction

[FrameCurvature](LeanGauge/FrameCurvature.lean) differentiates the two
connection components along intersecting paths. Given a common base frame
and equal mixed derivatives, the mixed terms cancel. For a smooth unit
pair Z the connection is Aμ = Im(Z†∂μZ). Its curvature is

    Fμν = 2 Im[(∂μZ)† ∂νZ].

The unit constraint leaves one complex direction transverse to the frame.
Writing Hμ = det[Z,∂μZ], the same curvature is 2 Im(conj(Hμ) Hν).
The theorem `rank_bound` proves the exact pointwise restriction

    F01 F23 − F02 F13 + F03 F12 = 0.

In electromagnetic notation this means E·B = 0, up to sign convention.
For example F01 = F23 = 1 with all other independent components zero is
excluded. This necessary condition alone does not classify globally realizable
fields. It applies to a single smooth two-component frame. It does not
restrict the separate three-component face prescription.

## 2. Decompose the native energy

[BondLimit](LeanGauge/BondLimit.lean) keeps the amplitude and the orientation.
For unit frames p,q let L = Zₚ† Zq and D = det[Zₚ,Zq]. For endpoint
amplitudes x,y use

    Q(x,y) = |L y − x|² + |D y|².

On the polarized family χ = R(Z₁,Z₂,0), Ψ = (0,0,u), put v = R u / 19.
The entire spatial bond cost is w/2 times Q(Rₓ,Rᵧ) + Q(vₓ,vᵧ).
This identity includes zero overlap. The local potential remains

    (R²−361)⁶/(4·19⁸) + R²|u|²/2 + |u|⁴/4.

For the separate real axial family χ = (x,y,z), Ψ = (0,0,u),
[AxialAction](LeanGauge/AxialAction.lean) evaluates the actual imported
bond and site definitions. For either transverse component x the bond
bracket is (X−x)² + (UX−ux)²/361, with capital letters at the neighbor.
The axial component contributes its spring. The incident variation counts
both bond directions. The two transverse Euler tests hold with the other
coordinates fixed during each variation. They do not prove that arbitrary
nonvacuum axial data stay in this family.

## 3. Long wavelengths

For a smooth path and scalar amplitude v the exact directional limit
of Q divided by the squared separation is

    |v′ + i A v|² + |H v|².

For real R the first term is R′² + R²A². The leading gradient energy
retains phase stiffness and turning. No independent curvature-squared
term has been obtained from this expansion.

[StencilLimit](LeanGauge/StencilLimit.lean) proves that the weighted
spatial spring on smooth samples tends to 6|∇f|² for each real component.
The full gradient includes longitudinal variations. The stencil correction
vanishes exactly on axial samples. For the sign-averaged Fourier factors
aᵢ = cos(kᵢδ), set dᵢ = 2(aᵢ−1). The difference between the reciprocal
stencil and 12 times the face Laplacian is 2 Σᵢ<ⱼ dᵢdⱼ. After division
by δ² it vanishes when dᵢ/δ² have finite limits.

For the transverse vacuum preparation the on-site and wedge energies vanish,
the third component is constant and the temporal step is hδ. Each axial
neighbor layer has weight 6. The local directed energy averages the two
neighboring magnetic squares. [AxialLimit](LeanGauge/AxialLimit.lean)
proves the scaled action density limit for each transverse component.
Adding them gives

    ℒtransverse = (|E|² − 12|B|²)/2.

This is the Maxwell form for this sector in native units. The limit is
a smooth-sampling result. It neither establishes convergence of arbitrary
lattice solutions nor removes general longitudinal energy.

## 4. Native finite-grid equations and the source test

[FaceForce](LeanGauge/FaceForce.lean) reindexes the reciprocal bonds to
obtain the full spring force. [FaceMaxwell](LeanGauge/FaceMaxwell.lean)
works on finite additive grids. Use periodic coordinate steps for the
physical C19 stencil. Let A be the real part of χ, E = −ΔₜA/h and B
the forward spatial curl of A. Write Δface for the sum of backward-forward
second differences and L19 for twice the weighted neighbor-minus-center
sum. Let N be the real χ derivative of the on-site and wedge energies
evaluated on the original complex fields.

    ρeff = div⁻ E
    Jeff = 12 grad⁺ div⁻ A + (L19 − 12 Δface) A − N
    div⁺ B = 0
    ΔₜB/h = −curl⁺ E
    ΔₜE/h = 12 curl⁻ B − Jeff
    Δₜρeff/h + div⁻ Jeff = 0

Ampère uses the middle configuration and the two adjacent electric
intervals. Faraday is kinematic. The electric Gauss law defines the
effective charge. The current formula comes from the force and discrete
curl identity. Continuity follows from those equations. There is no
independent identification with a matter Noether current.

The source vanishes for zero Ψ, fixed vacuum magnitude, transverse data
and matching stencils. These are the relevant properties of the approved
axial light wave. Outside this sector the distinction matters.

[Longitudinal](LeanGauge/Longitudinal.lean) gives a 2³ periodic state with
Ψ = 0 and χ = (0,0,±19) alternating by layer. All magnetic components
vanish. At the origin the axial current is 2·12·(−38) = −912.
This is a valid instantaneous native configuration, not a claim of a
stationary solution. The example excludes an identification of Jeff
with a source that always vanishes in the absence of matter.

## Remaining physical question

Can additional dynamical constraints select a sector where longitudinal
and radial responses are controlled and the remaining current equals
the independently derived matter current? The [matter conservation calculation](NOETHER.md) now excludes a
universal identification and specifies necessary restrictions.
The present results supply no value for electric charge.
