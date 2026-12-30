import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "6e13055f085dd4d867eaabdab9ec70e44fb68b7c"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "6e7df577034c353db8ec51e49c96cfb455f3147c"
