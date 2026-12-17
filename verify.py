"""Rebuild the gauge library and check every imported project declaration."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run(*cmd):
    if cmd[0] == 'lake' and os.environ.get('C19_PACKAGES'):
        cmd = ('lake', '--packages=' + os.environ['C19_PACKAGES'], *cmd[1:])
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, encoding="utf-8")
    output = result.stdout + result.stderr
    print(output.encode("ascii", "replace").decode())
    result.check_returncode()
    if "warning:" in output:
        raise SystemExit("Unexpected compiler warning")
    return output


run(sys.executable, "stress.py")
run("lake", "build", "LeanGauge", "LeanGauge.EnvironmentAudit")
out = run("lake", "env", "lean", "-DwarningAsError=true", "Audit.lean")
if "LEAN_GAUGE_ENVIRONMENT_AUDIT_PASS" not in out:
    raise SystemExit("Missing compiled-environment result")
expected = {".".join(p.relative_to(ROOT).with_suffix("").parts) for p in (ROOT / "LeanGauge").rglob("*.lean")}
found = {line.split()[-1] for line in out.splitlines()
         if line.startswith("LEAN_GAUGE_AUDITED_MODULE ")}
if expected - found:
    raise SystemExit(f"Unaudited modules: {sorted(expected - found)}")
for line in (ROOT / "Audit.lean").read_text(encoding="utf-8").splitlines():
    if line.startswith("#print axioms "):
        name = line.split()[-1]
        if f"'{name}' depends on axioms:" not in out and f"'{name}' does not depend" not in out:
            raise SystemExit(f"No dependency report for {name}")
print("LEAN_GAUGE_VERIFICATION_PASS")
