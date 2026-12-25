import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "f7362a7c68a21b913292f2d4fd2f2abb8a95f629"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "ea8060a4994a36c8b0f7c457f859759a680bc1de"
