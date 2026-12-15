import Lake
open Lake DSL
package LeanGaugeDerivation
require LeanDiracDerivation from git
  "https://github.com/gpartin/LeanDiracDerivation.git" @ "b8e8807cbb5661446389094e208c5684befb2c74"
@[default_target]
lean_lib LeanGauge
