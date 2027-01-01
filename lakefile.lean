import Lake
open Lake DSL

package LeanGaugeDerivation

@[default_target]
lean_lib LeanGauge

require C19Core from git "https://github.com/gpartin/C19Core.git" @ "0604380407f4bf6806e378802ae226bcc0826383"

require LeanDiracDerivation from git "https://github.com/gpartin/LeanDiracDerivation.git" @ "2f6c5c4ba171ca7acf96c89e79a9ff3a8f90a2d2"
require Physlib from git "https://github.com/leanprover-community/physlib.git" @ "1086452ebb02c5a1390630040c8ccf2f857d510e"

require TauCeti from git "https://github.com/TauCetiProject/TauCeti" @ "8da081f38942c3b2b4930ac863f772106d6ef9d8"
