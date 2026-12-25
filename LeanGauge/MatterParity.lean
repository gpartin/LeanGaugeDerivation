/-
Copyright (c) 2026 G. D. Partin.
Authors: G. D. Partin
-/
module

public import LeanGauge.CurrentComparison

/-! # Opposite conjugation behavior of the two source prescriptions -/

@[expose] public section
namespace LeanGauge.Matter
open LeanDirac
noncomputable section
variable {S E : Type}

/-- Conjugate both native fields componentwise. -/
def mirror (s : State S) : State S :=
  ⟨fun x i => star (s.psi x i), fun x i => star (s.chi x i)⟩

private theorem reflect_wedge (s : State S) (x : S) (i : Fin 3) :
    area (mirror s) i x = star (area s i x) := by
  fin_cases i <;> simp [area, mirror, wedge, mul_comm]

private theorem reflect_cross (u v : ℂ) : cross (star u) (star v) = -cross u v := by
  simp [cross, Complex.mul_im]
  ring

theorem mirror_charge (s t : State S) (x : S) (h : ℝ) :
    charge h (mirror s) (mirror t) x = -charge h s t x := by
  simp only [charge, mirror, reflect_cross, Finset.sum_neg_distrib, neg_div]

theorem mirror_flux (s : State S) (b : Bond S) :
    flux (mirror s) b = -flux s b := by
  have reflected (i : Fin 3) (x : S) :
      nativeArea (mirror s) i x = star (nativeArea s i x) := by
    simpa only [nativeArea, area] using reflect_wedge s x i
  simp only [flux, reflected, reflect_cross, Finset.sum_neg_distrib, mul_neg]

private theorem reflect_line (s v : State S) (t : ℝ) :
    stateLine (mirror s) (mirror v) t = mirror (stateLine s v t) := by
  simp [stateLine, mirror, c3Line, c3Add, c3ScaleReal]
  exact ⟨rfl, rfl⟩

private theorem reflect_site (s : State S) (x : S) :
    substrateSitePotential 19 (mirror s) x = substrateSitePotential 19 s x := by
  simp [substrateSitePotential, mirror, density]

private theorem reflect_bond (s : State S) (b : Bond S) :
    exteriorAreaBond 19 (mirror s) b = exteriorAreaBond 19 s b := by
  have e (s : State S) : exteriorAreaBond 19 s b = b.weight / (2 * 19^2) *
      ∑ i, Complex.normSq (area s i b.target - area s i b.source) := rfl
  rw [e, e]
  simp only [reflect_wedge, ← star_sub]
  simp only [Complex.star_def, Complex.normSq_conj]

variable [Fintype S] [Fintype E]

theorem mirror_energy (s : State S) (b : E → Bond S) :
    substratePotential 19 (mirror s) b = substratePotential 19 s b := by
  have spring (e : Bond S) :
      substrateChiSpringBond (mirror s) e = substrateChiSpringBond s e := by
    simp only [substrateChiSpringBond, mirror, density, difference, ← star_sub]
    simp only [Complex.star_def, Complex.normSq_conj]
  simp only [substratePotential, reflect_site, reflect_bond, spring]

theorem mirror_gradient (s v : State S) (b : E → Bond S) :
    substratePotentialFirstVariation 19 (mirror s) (mirror v) b =
      substratePotentialFirstVariation 19 s v b := by
  have h := substrate_potential_hasDerivAt 19 (mirror s) (mirror v) b
  simp only [reflect_line, mirror_energy] at h
  exact h.unique (substrate_potential_hasDerivAt 19 s v b)

omit [Fintype S] in
private theorem same_A (s : State S) : Face.A (mirror s) = Face.A s := by
  funext i x
  simp [Face.A, mirror]

private theorem same_reaction (s : State S) (G : C19Lattice S) (j : Fin 3) (x : S) :
    Face.nonSpring G (mirror s) j x = Face.nonSpring G s j x := by
  have eq : mirror (⟨0,probe x j 1⟩ : State S) = ⟨0,probe x j 1⟩ := by
    simp [mirror, probe]
    exact ⟨rfl, rfl⟩
  have h := mirror_gradient s ⟨0,probe x j 1⟩ (c19Bond G)
  rw [eq] at h
  simp only [substratePotentialFirstVariation, Face.spring_gradient, same_A] at h
  exact add_right_cancel h

variable [AddCommGroup S]

theorem face_even (e : Face.Steps S) (G : C19Lattice S) (s : State S) (j : Fin 3) (x : S) :
    Face.current e G (mirror s) j x = Face.current e G s j x := by
  simp only [Face.current, same_A, same_reaction]

theorem routed_odd (e : Face.Steps S) (G : C19Lattice S) (s : State S) (j : Fin 3) (x : S) :
    routed e G (mirror s) j x = -routed e G s j x := by
  simp only [routed, mirror_flux, mul_neg, Finset.sum_neg_distrib]

/-- At a fixed normalization, matching on a state and its conjugate forces zero response. -/
theorem paired_obstruction (e : Face.Steps S) (G : C19Lattice S) (s : State S)
    (j : Fin 3) (x : S) (q : ℝ) (hq : q ≠ 0)
    (one : Face.current e G s j x = q * routed e G s j x)
    (two : Face.current e G (mirror s) j x = q * routed e G (mirror s) j x) :
    Face.current e G s j x = 0 ∧ routed e G s j x = 0 := by
  rw [face_even, routed_odd, mul_neg] at two
  have z : q * routed e G s j x = 0 := by linarith
  exact ⟨one.trans z, (mul_eq_zero.mp z).resolve_left hq⟩

end
end LeanGauge.Matter
