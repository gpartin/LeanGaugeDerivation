# Does the matter phase current equal the C19 Maxwell source?

**No universal constant makes them equal.** The native action has an exact
matter-phase conservation law. The face Maxwell construction also conserves
its effective source. They agree at zero for the transverse vacuum data.
They can differ even on spatially uniform data with zero net phase charge.

## 1. Which symmetry?

[MatterPhase](LeanGauge/MatterPhase.lean) checks a constant unit complex
rotation Ψ → gΨ and Ψ̇ → gΨ̇ with χ and χ̇ fixed in the imported Lagrangian.
This is the matter U(1) of the native fields. Identifying it with electric
charge carried by a derived Dirac spinor would need an additional theorem.

For a site x, write Wₓ = χₓ ∧ Ψₓ and use the Hermitian product
⟨u,v⟩ = Σᵢ conj(uᵢ) vᵢ. Let h be the nonzero time step. The spatial flux
of one directed energy term x → y with weight w and the time-link charge are

    jₓᵧ = −(w/19²) Im⟨Wₓ,Wᵧ⟩
    Qₓ(n+½) = Im⟨Ψₓ(n),Ψₓ(n+1)⟩ / h.

The sign convention uses the phase generator +i and outward spatial flux.
The reverse directed term is counted separately. In C19 each physical
neighbor interaction has both orientations. Doubling j again would double count.

[TimeCharge](LeanGauge/TimeCharge.lean) differentiates the kinetic time-link
action |Ψ(next)−Ψ(now)|²/(2h) with independent infinitesimal endpoint
phases a and b. The result is (b−a)Q. For the spatial energy, the variation
on x → y is (aₓ−aᵧ)jₓᵧ. Site terms and χ springs have zero phase variation.
`link_response` checks that this same j is the derivative of the earlier
linked bond at identity with unit phase rate. No added link is required in
the native conservation proof.

## 2. Exact local conservation

[Noether](LeanGauge/Noether.lean) reconstructs the infinitesimal rotation
from real and imaginary coordinate probes. Applying the native force and
the centered position update yields

    (Qₓ(n+½) − Qₓ(n−½))/h + outgoingₓ − incomingₓ = 0.

Every bond contributes once at each endpoint with opposite signs. Summing
over the finite sites proves exact conservation of total phase charge.
No continuum limit or restriction to a polarized family enters this proof.

## 3. Compare on the same grid

The matter flux lives on all 18 directed neighbor bonds. The face field
has three positive coordinate components. [MatterRouting](LeanGauge/MatterRouting.lean)
sends a diagonal along its coordinate steps in axis order. Intermediate
endpoints cancel. Lean checks the endpoint on the periodic lattice and
proves the routed divergence equals the original net outward flux.

Let Jₘ denote this routing and q a proposed fixed conversion factor.
The difference between the two densities obeys

    Δₜ(ρeff − qQ)/h = q div⁻ Jₘ − div⁻ Jeff.

Matching divergences propagates an initial density match. It leaves a
possible divergence-free difference between the currents. Changing the
routing can change face values. The total-charge argument below does
not depend on a choice of path.

## 4. Three tests on native data

[CurrentComparison](LeanGauge/CurrentComparison.lean) proves the following.

* **Transverse vacuum.** For Ψ = 0, |χ| = 19, divergence-free face data
  on the adjacent layers and coincident axial stencils, both charge
  densities and both currents are zero. The [accepted C19 light wave](https://github.com/LeanPool/lean-pool/blob/d68a429a64e611e3187fc28500c23f441e2e55b5/LeanPool/C19FieldSectors/Stage2/CorkscrewMaxwell.lean)
  has this preparation. Its electric and magnetic fields remain nonzero.
  The local theorem takes the preparation as hypotheses. The separate
  LeanPool project is a reference, not an imported dependency.
* **Neutral matter.** Take identical initial layers with χ = (19,0,0)
  and Ψ = (0,0,1) everywhere. Both densities vanish and every matter
  flux vanishes. The first face current component is −19. This is the
  radial response to the site interaction. All spatial gradients vanish.
  These are valid starting layers, with no claim of equilibrium.
* **Charged matter.** Rotate only the previous Ψ by −i. Each site has
  Q = 1/h. On a closed periodic grid the total face charge, a divergence,
  always vanishes. The theorem `mismatch_exists` constructs the entire
  centered recurrence. At every step, for every nonzero q, at least one
  site fails ρeff = qQ. Boundaries or a compensating background would
  change the comparison and are outside this calculation.

## 5. A symmetry test independent of those examples

[MatterParity](LeanGauge/MatterParity.lean) proves that conjugating both
native fields preserves the potential and the real χ response. Both
face sources are unchanged. Matter Q and j reverse sign. If the same
nonzero q works on a state and its conjugate, the matching spatial
currents must vanish. This is a statement about componentwise complex
conjugation. It does not assume a physical identification with the
charge-conjugation operator of the Dirac field.

A restricted identification would need an independently justified sector
or a different electromagnetic observable. Any proposed sector must address
boundary flux or neutrality, the radial reaction and how the observable
transforms under conjugation. The present results do not fix q.
