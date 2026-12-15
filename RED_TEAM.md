# Scope and adversarial checks

Run `python verify.py`. The eighteen tests in `stress.py` independently evaluate
examples with finite precision. The Lean proofs establish the exact identities.

| Attempted inference | Check and outcome |
| --- | --- |
| A nontrivial bundle forces curvature on a graph | `no_section` assumes continuity on the full sphere. `lift_sites` permits arbitrary choices on sites and `flat` cancels every exact closed walk. |
| Every projected edge is a unit phase | `exceptional_pair` has zero overlap. `unit_projected` explicitly requires nonzero overlap. |
| Normalization preserves native energy | With overlap 3/5 and both amplitudes 1, the bracket in `native_overlap` is 4/5. Normalization gives zero. The determinant in `overlap_gap` tracks the lost magnitude. |
| The original action is locally phase invariant | `cut_gap` detects a change of Ψ alone. `spring_gap` detects a joint flip. Neither test excludes other transformations or effective symmetries. |
| The projected phase determines the Maxwell potential | Reversing the example loop conjugates the phase. Fluxes separated by 2π/(qh²) give the same exponential when qh ≠ 0. A real potential and field action enter separately. |
| The source is automatically the electron current | `shared_source` needs signed bond rates. A central difference checks their signs. `discrete_continuity` requires stationarity at every site and direction. No identification with a spinor current follows. |
| The continuum theorem proves convergence of solutions | `smooth_maxwell` assumes positive spacings tending to zero, exact smooth samples, stationarity and a converging source. Interpreting all slices as one field requires compatibility. |
| Charge is predicted | Rescaling q and A inversely leaves the matter phase unchanged. The link calculation cannot fix q. |

## Dynamic polarization checks

* A fixed radius fails even on uniform data. The exact next real component
  at two identical starting positions is 19(1 − h²u²). At hu = 1 it vanishes.
* The component subspace is closed under the defined centered update for
  arbitrary finite bonds. Independent finite differences at three unequal
  sites test every excluded real and imaginary direction with a nonzero
  in-plane derivative as a control.
* The radial and orientation equations retain the bending terms. A numerical
  test recombines them for a large orientation change. No bound on the step
  size, numerical stability or continuum existence follows from closure.
* Smooth native overlaps generate a first-order phase. The rotating-frame
  test checks the sign numerically. The theorem concerns a prescribed path,
  with no assertion that lattice solutions converge to such paths.
* A flat square with two sign crossings has spring cost 1444 for unit
  weights. The Lean argument covers any C19 sign cut with a crossing.

See [the theorem map](DYNAMICS.md). A derivation of native electromagnetism
still needs an effective field action, a physical current and charge
normalization. Earlier conditional Maxwell results retain their hypotheses.

## C19 face-field checks

The two-component curvature has vanishing Pfaffian. On the real C19
corkscrew the imaginary overlap rate vanishes, whereas the magnetic face
signal does not. The new tests cover both launch handednesses, the
curvature restriction, independent full-energy finite differences on
a nonuniform 3³ periodic grid, the long-wave symbol and a 2³ longitudinal
counterexample. The last gives a current component of −912 with Ψ = 0.
The exact [face-field statements](FACE_FIELDS.md) do not identify this
source with a charged particle or assume the noncompact link action.

## Matter current checks

* Independently vary the two endpoint phases of a complex wedge bond.
  Check its finite difference, reversed orientation and unit-rate link derivative.
* On a nonuniform periodic 3³ grid, obtain matter accelerations by central
  differences of the incident energy. Check local and summed charge balance
  and three face-routing conventions. Reversing the global axis order swaps
  the two reciprocal paths. Sending both orientations along the same path
  changes individual face values while preserving divergence.
* Differentiate the on-site energy in the uniform neutral example. Confirm
  the sign of the face response and the quarter-turn time-link charge.
* See [the formal comparison](NOETHER.md) for the periodic total-charge
  obstruction, the neutral counterexample and the conjugation test.

## Final release review

The conjugation regression uses complex two-site data with nonzero charge,
flux and bond response. Reversing all imaginary parts reverses charge and
flux while preserving the real bond response. The exact comparison in
`MatterParity.lean` includes the full native potential.

The finite-grid obstruction assumes periodic or otherwise closed additive
grids. A boundary can carry net electric flux. The pointwise conjugation
test separately requires both a state and its conjugate in the tested family.
The results leave open restricted preparations and other field observables.
