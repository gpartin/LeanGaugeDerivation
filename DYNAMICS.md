# What survives when χ can change length?

The original C19 action gives a way to compare neighboring fields. The
first question is whether the configurations used for that comparison
survive an update of the original equations.

## 1. Start with the unrestricted force

[Dynamics](LeanGauge/Dynamics.lean) defines acceleration with the original
kinetic metric B = 1. For each component it takes the negative directional
derivatives of the imported potential along the real and imaginary axes.
The derivative theorem comes from LeanDirac. Every directed bond contributes,
including incoming bonds. For C19 use `b = c19Bond G`.

Set Ψ = (0,0,u) and χ = (a,b,0) at every site. All three entries u, a and b
can be complex, vary between sites and evolve. The proof first tests forces
in the omitted directions, before setting any acceleration to zero.

* The on-site energy depends on squared lengths, whose first derivatives
  vanish in the omitted directions.
* The spring difference lies in the allowed χ plane.
* The wedge has only 02 and 12 components. Its variation in an omitted
  direction has only a 01 component. Their real inner product vanishes.

`normal_zero` proves this cancellation for the complete potential.
`acceleration_closed` puts the resulting acceleration in the same subspace.
Given two starting positions in that subspace, `plane_preserved` proves
closure at every position-Verlet step for any finite directed bond list.

    X₊ = 2X − X₋ + h² a(X)

Here X contains both fields, h is the time step and a is the native
acceleration. This is an exact discrete statement. It does not prove a
continuous-time existence or uniqueness theorem.

## 2. Let the length evolve

[Amplitude](LeanGauge/Amplitude.lean) checks uniform real data χ = (r,0,0),
Ψ = (0,0,u). Every spatial difference vanishes. The remaining acceleration
of the first real χ component is

    aχ = −r [3(r² − 19²)⁵ / 19⁸ + u²].

At r = 19 and u = 1 this is −19. The radial well has zero slope there,
but the interaction between the fields exerts a force. Two identical
starting positions at r = 19 give the next signed component 19(1 − h²u²).
That initialization differs from the half-acceleration first step often
used for a prescribed initial velocity.

Where χ is nonzero, `plane_factor` reconstructs R = √density(χ) and a
unit quaternion p whose two complex coordinates form Z. Thus χ = R(Z₁,Z₂,0).
At zero radius the Cartesian update remains defined and no direction is selected.

For a bond x → y of weight w define vₓ = Rₓuₓ/19 and z = Zₓ†Zᵧ.
The exact native wedge energy from `breathing_overlap` is

    w/2 [ |vₓ|² + |vᵧ|² − 2 Re(conj(vₓ) z vᵧ) ].

Changes in length alter how strongly neighboring amplitudes interfere.
This identity also holds at zero radius for any supplied unit frame.

## 3. Separate length from turning

[Split](LeanGauge/Split.lean) uses the real inner product on complex
components. Write Z for the current unit direction padded with a zero
third component. Subscripts − and + denote the prior and following steps.
Let c± = ⟨Z±, Z⟩, aᵣ = ⟨aχ, Z⟩ and P(v) = v − ⟨v,Z⟩Z.

    R₊ − 2R + R₋ = h² aᵣ + R₊(1 − c₊) + R₋(1 − c₋)
    R₊ P(Z₊) + R₋ P(Z₋) = h² P(aχ)

The first line includes the effect of turning. The second keeps the
part perpendicular to the current direction in the real inner product,
including the phase direction. `native_split` proves both directions of
the equivalence to the χ update with the actual force. Only the central
direction needs unit norm for this algebra. The full Cartesian update
still supplies Ψ and remains usable through zeros.

## 4. A phase term from the raw overlap

[NativeConnection](LeanGauge/NativeConnection.lean) takes a differentiable
unit frame Z(t) along a real parameter t. The derivative of Z†Z = 1
forces Z†Z′ to have zero real part. Put A = Im(Z†Z′) at t = 0.
For a differentiable complex amplitude v, `native_connection` gives

    d/dt [ Z(0)† Z(t) v(t) ] at 0 = v′(0) + i A v(0).

This uses the raw overlap. No division by its magnitude or exponential
link enters the proof. Under a frame phase g with g′ = i k g, the
coefficient shifts to A + k by `frame_shift`. This convention transports
the second endpoint back to the first. Matching the earlier exp(−iqAh)
notation would require identifying this rate with −q times that potential.

The input is a smooth path. We have not shown that the discrete updates
generate such a continuum path, that the matter field compensates every
phase change, or that this coefficient is the electron's gauge potential.

## 5. A direct test of a square-only field action

[SquareEnergy](LeanGauge/SquareEnergy.lean) sets Ψ = 0 and χ = (±19,0,0).
These are test configurations, with no stationarity assumption. Every
projected link is a sign and every square product equals 1. Yet a sign
crossing changes χ by 38, so the spring costs w·38²/2 = 722w.

For any C19 geometry admitting such a cut, `no_square_energy` rules out
**any function of all projected square phases alone** reproducing the
native potential on every unit frame at fixed radius and zero matter.
A separate effective curvature term could still coexist with other energy
terms. Testing that possibility requires retaining the spring, amplitude
and orientation contributions through a controlled limiting calculation.
