import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "42fa2f292425e150ec916830c7422ad3d5ef5d6b"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "88320fa6e5e5be5f8333c09e674867fc4c8947a1"
