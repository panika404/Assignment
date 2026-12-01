#!/usr/bin/env python3
"""Validate the Collatz reference and assert the AWK coercion micro-example."""
from pathlib import Path
from shutil import copytree, ignore_patterns
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
EXERCISE = "exercises/practice/collatz-conjecture"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="collatz-check-") as temp:
        scratch = Path(temp) / "repo"
        copytree(ROOT, scratch, ignore=ignore_patterns(".git", "__pycache__"))
        result = subprocess.run(
            ["bash", "bin/validate_one_exercise", EXERCISE], cwd=scratch,
            text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        print(result.stdout)
        counts = [int(n) for n in re.findall(r"(?m)^1\.\.(\d+)$", result.stdout)]
        if result.returncode != 0:
            raise SystemExit("Collatz reference tests failed.")
        if not counts or max(counts) == 0:
            raise SystemExit("Validator reported zero tests.")

        demo = subprocess.run(
            ["gawk", 'BEGIN { field = "16"; print field / 2 }'],
            cwd=scratch, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False,
        )
        if demo.returncode != 0 or demo.stdout.strip() != "8":
            raise SystemExit("Numeric-coercion micro-example did not produce 8.")
        print("PASS: AWK numeric coercion example produced 8.")
        print(f"PASS: Collatz validator ran {max(counts)} tests.")


if __name__ == "__main__":
    main()
