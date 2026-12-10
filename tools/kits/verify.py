"""Verify a starter kit against its private reference solution.

For each kit with a private folder under assessments-private/ containing
verify.json, this script:
  1. copies the starter kit to a temporary folder and runs its tests,
     expecting them to FAIL (the starter is incomplete by design), unless
     verify.json sets "starter_passes": true;
  2. overlays the reference solution, adds the hidden tests and runs the
     tests again, expecting them to PASS.

Usage: python tools/kits/verify.py [kit-path ...]
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KITS = ROOT / "starter-kits"
PRIVATE = ROOT / "assessments-private"


def run(cmd: list[str] | str, cwd: Path, env_extra: dict | None = None) -> tuple[int, str]:
    import os
    env = dict(os.environ, **(env_extra or {}))
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env,
                          shell=isinstance(cmd, str), timeout=1800)
    return proc.returncode, proc.stdout[-3000:] + proc.stderr[-3000:]


def verify(kit: Path) -> bool:
    rel = kit.relative_to(KITS)
    priv = PRIVATE / rel
    cfg_path = priv / "verify.json"
    if not cfg_path.exists():
        print(f"SKIP {rel}: no private verify.json")
        return True
    cfg = json.loads(cfg_path.read_text())
    cmd = cfg["test_cmd"]
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / kit.name
        shutil.copytree(kit, work, ignore=shutil.ignore_patterns(
            "node_modules", ".venv", "__pycache__", ".pytest_cache", "test-results"))
        for step in cfg.get("setup", []):
            code, out = run(step, work)
            if code:
                print(f"FAIL {rel}: setup step failed: {step}\n{out}")
                return False
        code, out = run(cmd, work)
        starter_passes = cfg.get("starter_passes", False)
        if starter_passes and code != 0:
            print(f"FAIL {rel}: starter tests should pass but failed\n{out}")
            ok = False
        elif not starter_passes and code == 0:
            print(f"FAIL {rel}: starter tests pass, but the starter should be incomplete")
            ok = False
        for src, dest in cfg.get("overlay", {}).items():
            src_path, dest_path = priv / src, work / dest
            if src_path.is_dir():
                shutil.copytree(src_path, dest_path, dirs_exist_ok=True)
            else:
                dest_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_path, dest_path)
        code, out = run(cfg.get("hidden_cmd", cmd), work)
        if code != 0:
            print(f"FAIL {rel}: reference solution fails the tests\n{out}")
            ok = False
    print(f"{'OK  ' if ok else 'FAIL'} {rel}")
    return ok


def main(argv: list[str]) -> int:
    kits = [Path(a).resolve() for a in argv] if argv else sorted(
        p.parent for p in KITS.glob("programme-*/*/README.md"))
    results = [verify(k) for k in kits]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
