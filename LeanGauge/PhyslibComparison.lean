/-
Copyright (c) 2026 G. D. Partin. All rights reserved.
Released under MIT license as described in the file LICENSE.
-/
module

public import LeanGauge.Projected
public import Physlib.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.U1
public import PhyslibAlpha.LatticeQFT.WilsonLoop

@[expose] public section
noncomputable section
namespace LeanGauge.PhyslibComparison
open LeanDirac Quaternion
open scoped ComplexConjugate
open LatticeQFT.WilsonLoop

abbrev U1 := GlobalGaugeGroup.U1.toSubgroup

private theorem mem_unitary_of_norm_one (z : ℂ) (hz : ‖z‖ = 1) : z ∈ unitary ℂ := by
  apply Unitary.mem_iff_self_mul_star.mpr
  change z * conj z = 1
  rw [Complex.mul_conj, ← Complex.sq_norm, hz]
  norm_num

def unitaryPhase (z : ℂ) (hz : ‖z‖ = 1) : unitary ℂ := ⟨z, mem_unitary_of_norm_one z hz⟩
def nativeLink (p q : Q) (h : overlap p q ≠ 0) : U1 :=
  GlobalGaugeGroup.U1.groupEquiv (unitaryPhase (projected p q) (unit_projected h))
def framePhase (u : Q) (hu : Phase u) : U1 :=
  GlobalGaugeGroup.U1.groupEquiv (unitaryPhase (readK u) (phase_norm hu))

def scalarRead (g : U1) : ℂ := (GlobalGaugeGroup.U1.groupEquiv.symm g : unitary ℂ)
@[simp] theorem read_link (p q : Q) (h : overlap p q ≠ 0) :
    scalarRead (nativeLink p q h) = projected p q := by simp [scalarRead, nativeLink, unitaryPhase]
@[simp] theorem read_phase (u : Q) (hu : Phase u) :
    scalarRead (framePhase u hu) = readK u := by simp [scalarRead, framePhase, unitaryPhase]
@[simp] theorem read_mul (a b : U1) : scalarRead (a*b) = scalarRead a * scalarRead b := by
  simp [scalarRead, map_mul]
@[simp] theorem read_one : scalarRead (1 : U1) = 1 := by simp [scalarRead]
@[simp] theorem read_inv (a : U1) : scalarRead a⁻¹ = conj (scalarRead a) := by
  unfold scalarRead
  rw [map_inv]
  rfl

theorem scalarRead_injective : Function.Injective scalarRead := by
  intro a b h
  apply GlobalGaugeGroup.U1.groupEquiv.symm.injective
  exact Subtype.ext h

/-- The actual projected overlap changes by Physlib's independent change of
site bases on its actual U(1) group. Nonzero overlap is an explicit domain
restriction; zero overlaps are not silently assigned a phase. -/
theorem external_change_basis (p q u v : Q) (hu : Phase u) (hv : Phase v)
    (h : overlap p q ≠ 0) :
    ∃ ht : overlap (p*u) (q*v) ≠ 0,
      nativeLink (p*u) (q*v) ht =
        changeBasis (framePhase u hu) (nativeLink p q h) (framePhase v hv) := by
  have hcov := projected_covariant p q u v hu hv
  have ht : overlap (p*u) (q*v) ≠ 0 := by
    intro hz
    have he : projected (p*u) (q*v) = 0 := by simp [projected, phaseOf, hz]
    have hn := congrArg norm (he.symm.trans hcov)
    simp [norm_mul, Complex.norm_conj, phase_norm hu, phase_norm hv, unit_projected h] at hn
  refine ⟨ht, scalarRead_injective ?_⟩
  simpa only [read_link, changeBasis, read_mul, read_inv, read_phase] using hcov

/-- Every nondegenerate finite native path admits independently defined U(1)
site bases that trivialize all its open-chain links. This uses the imported
finiteOpenChain theorem, not a new local implementation of it. -/
theorem open_chain {N : ℕ} (p : Fin (N+1) → Q)
    (h : ∀ j : Fin N, overlap (p j.castSucc) (p j.succ) ≠ 0) :
    ∃ w : Fin (N+1) → U1, w 0 = 1 ∧ ∀ j : Fin N,
      changeBasis (w j.castSucc) (nativeLink (p j.castSucc) (p j.succ) (h j))
        (w j.succ) = 1 := finiteOpenChain (fun j => nativeLink (p j.castSucc) (p j.succ) (h j))

/-- The existing native curved square is already a three-link cycle with a
fourth identity link. Verify its actual overlap domain before representing it. -/
theorem curved_links_nonzero : overlap 1 pFrame ≠ 0 ∧ overlap pFrame qFrame ≠ 0 ∧
    overlap qFrame 1 ≠ 0 := by
  have a : (overlap 1 pFrame).re = 3/5 := by norm_num [overlap, readK, pFrame]
  have b : (overlap pFrame qFrame).im = 16/25 := by
    norm_num [overlap, readK, pFrame, qFrame, Quaternion.imJ_mul]
  have c : (overlap qFrame 1).re = 3/5 := by norm_num [overlap, readK, qFrame]
  refine ⟨?_,?_,?_⟩
  · intro h; rw [h] at a; norm_num at a
  · intro h; rw [h] at b; norm_num at b
  · intro h; rw [h] at c; norm_num at c

def firstLink : U1 := nativeLink 1 pFrame curved_links_nonzero.1
def secondLink : U1 := nativeLink pFrame qFrame curved_links_nonzero.2.1
def thirdLink : U1 := nativeLink qFrame 1 curved_links_nonzero.2.2

theorem native_loop_nonidentity : firstLink * secondLink * thirdLink ≠ 1 := by
  intro eq
  have h := congrArg scalarRead eq
  simp [firstLink, secondLink, thirdLink] at h
  have hi : projected 1 1 = 1 := by
    have hh : overlap 1 1 = 1 := by apply Complex.ext <;> norm_num [overlap, readK]
    simp [projected, phaseOf, hh]
  have hc := curved_square
  rw [hi, mul_one, h] at hc
  norm_num at hc

/-- The actual projected loop cannot be trivialized by arbitrary external
U(1) site bases. The independent triangle conjugacy identity supplies the
obstruction; no non-Abelian claim is made for this Abelian subgroup. -/
theorem curved_loop_not_flattened (a b c : U1) :
    ¬ (changeBasis a firstLink b = 1 ∧ changeBasis b secondLink c = 1 ∧
      changeBasis c thirdLink a = 1) := by
  rintro ⟨h₁,h₂,h₃⟩
  have h := triangleChangeBasis a b c firstLink secondLink thirdLink
  rw [h₁, h₂, h₃, mul_one, mul_one] at h
  have hh := congrArg (fun v : U1 => a*v*a⁻¹) h.symm
  simp only [mul_assoc, mul_inv_cancel_left, inv_mul_cancel_right, mul_one,
    one_mul] at hh
  exact native_loop_nonidentity hh.symm

end LeanGauge.PhyslibComparison
