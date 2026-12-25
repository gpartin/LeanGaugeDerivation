import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "eeb12d4d35b8f04385f0aab7f1f238e9bb264cce"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "ea8060a4994a36c8b0f7c457f859759a680bc1de"
