import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "f7362a7c68a21b913292f2d4fd2f2abb8a95f629"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "75718806f18c53429acbafd907627b794a8ea7ce"
