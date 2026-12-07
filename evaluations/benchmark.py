"""Prepare agent-visible workspaces; evaluate separately in a disposable sandbox."""
import argparse
import json
import pathlib
import shutil
import tempfile
import unittest
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CASES = json.loads((ROOT / "scenarios.json").read_text(encoding="utf-8"))

def prepare(case, dest):
    dest.mkdir(parents=True, exist_ok=False)
    for name, content in CASES[case]["files"].items():
        (dest / name).write_text(content, encoding="utf-8")
    (dest / "TASK.md").write_text(CASES[case]["prompt"] + "\n", encoding="utf-8")

def evaluate(case, source):
    # This is not a sandbox. Run only in an externally isolated evaluator
    # with no secrets, network, or access to other runs.
    with tempfile.TemporaryDirectory() as tmp:
        path = pathlib.Path(tmp)
        expected = CASES[case]["files"]
        for name in expected:
            src = source / name
            if src.is_symlink() or not src.is_file():
                return {"passed": False, "reason": "missing or unsafe source file"}
            shutil.copyfile(src, path / name)
        (path / "test_acceptance.py").write_text(CASES[case]["tests"], encoding="utf-8")
        try:
            p = subprocess.run([sys.executable, "-I", "-c",
                "import sys,unittest;sys.path.insert(0,'.');"
                "r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('.'));"
                "sys.exit(not r.wasSuccessful())"],
                cwd=path, capture_output=True, text=True, timeout=15)
        except subprocess.TimeoutExpired:
            return {"passed": False, "reason": "timeout"}
        return {"passed": p.returncode == 0, "exit_code": p.returncode,
                "output": (p.stdout + p.stderr)[-12000:]}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["prepare", "evaluate"])
    p.add_argument("case", choices=sorted(CASES))
    p.add_argument("workspace", type=pathlib.Path)
    a = p.parse_args()
    if a.mode == "prepare":
        prepare(a.case, a.workspace)
    else:
        result = evaluate(a.case, a.workspace)
        print(json.dumps(result))
        return 0 if result["passed"] else 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
