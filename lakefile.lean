import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "08d4e14fc0b26857a08f631224cb58794a5abeae"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "75718806f18c53429acbafd907627b794a8ea7ce"
