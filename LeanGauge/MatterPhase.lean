/-
Copyright (c) 2026 G. D. Partin.
Authors: G. D. Partin
-/
module

public import LeanGauge.Longitudinal
public import LeanGauge.Source
public import C19Core.MatterCharge
public import C19Core.BondCurrent

/-! Gauge comparisons consume the native phase-charge chain from C19Core. -/

@[expose] public section
namespace LeanGauge.Matter
open LeanDirac
noncomputable section
variable {S E : Type}

/-- Compatibility formula for the established Gauge current interface. -/
theorem flux_eq_sum (s : State S) (e : Bond S) :
    flux s e =
      -(e.weight / 19^2) * ∑ i, cross (area s i e.source) (area s i e.target) := rfl

theorem link_response (s : State S) (e : Bond S) :
    bondCurrent 19 s e (fun _ _ => 1) 1 = flux s e := by
  have aux (u v : ℂ) : response u v 1 = -2 * cross u v := by
    simp [response, cross, Complex.mul_im]
    ring
  simp only [bondCurrent, one_mul, aux, flux, nativeArea, area, ← Finset.mul_sum]
  ring

variable [Fintype S] [Fintype E]

theorem global_symmetry (s : State S) (v : Velocity S) (G : C19Lattice S)
    (g : ℂ) (hg : Complex.normSq g = 1) :
    substrateLagrangian 19 1 (twist s (fun _ => g))
      ⟨fun x i => g * v.psiDot x i, v.chiDot⟩ (c19Bond G) =
    substrateLagrangian 19 1 s v (c19Bond G) := by
  have hn : g ≠ 0 := by intro h; simp [h] at hg
  have hs := local_symmetry 19 s G (fun _ _ => 1) (fun _ => g) (fun _ => hg)
  have eq : shift (fun _ : S => g) (fun _ _ => 1) = fun _ _ => 1 := by
    funext x y
    simp [shift, hn]
  rw [eq, linked_reduction, linked_reduction] at hs
  unfold substrateC19Potential at hs
  unfold substrateLagrangian
  rw [hs]
  simp [kinetic, density, hg]

theorem phase_derivative (s : State S) (b : E → Bond S) (a : S → ℝ) :
    AnalyticHasDerivAt (fun t => substratePotential 19 (stateLine s ⟨rotation s a,0⟩ t) b)
      (∑ j, (a (b j).source - a (b j).target) * flux s (b j)) 0 := by
  rw [← phase_variation]
  exact substrate_potential_hasDerivAt _ _ _ _

end
end LeanGauge.Matter
