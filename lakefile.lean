import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "5c23753dadeb219dffe2400efdf8a5ca8737bae4"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "ea8060a4994a36c8b0f7c457f859759a680bc1de"
