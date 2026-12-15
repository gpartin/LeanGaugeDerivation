# Scope and adversarial checks

Run `python verify.py`. The five tests in `stress.py` independently evaluate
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

The polarization is a selected family of states. A derivation of native
electromagnetism would still need dynamical closure, an effective field action,
a source identified with matter and an independently justified normalization.
