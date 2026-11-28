#!/usr/bin/env python3
"""Run a Lean file and write a compact machine-readable verification record."""

import argparse
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path, nargs="?", help="Lean source file")
    parser.add_argument("--source", dest="source_flag", type=Path, help="Lean source file")
    parser.add_argument("--project", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=Path("lean-verification.json"))
    parser.add_argument("--timeout", type=int, default=120, help="maximum Lean run time in seconds")
    args = parser.parse_args()
    source = args.source_flag or args.source
    if source is None:
        parser.error("provide a Lean source file either positionally or with --source")
    project = (args.project or source.parent).resolve()
    if not source.is_absolute() and not source.exists():
        source = project / source
    command = ["lake", "env", "lean", str(source.relative_to(project))]
    timed_out = False
    try:
        result = subprocess.run(command, cwd=project, text=True, capture_output=True, timeout=args.timeout)
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        result = subprocess.CompletedProcess(command, 124, exc.stdout or "", exc.stderr or "timed out")
    record = {
        "checkedAt": datetime.now(timezone.utc).isoformat(),
        "command": " ".join(command),
        "project": str(project.resolve()),
        "source": str(source.resolve()),
        "exitCode": result.returncode,
        "passed": result.returncode == 0,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "hasSorry": "sorry" in source.read_text(encoding="utf-8"),
        "hasAdmit": "admit" in source.read_text(encoding="utf-8"),
        "timedOut": timed_out,
    }
    record["passed"] = record["passed"] and not record["hasSorry"] and not record["hasAdmit"]
    args.output.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("passed", "exitCode", "source", "hasSorry", "hasAdmit")}, ensure_ascii=False))
    raise SystemExit(0 if record["passed"] else 1)


if __name__ == "__main__":
    main()
