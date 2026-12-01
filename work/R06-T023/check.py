#!/usr/bin/env python3
"""Prove that the existing OCR zero test rejects a behavioral reference mutant."""
from pathlib import Path
from shutil import copytree, ignore_patterns
import json
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
EXERCISE = "exercises/practice/ocr-numbers"
OLD = 'digit[" _ | ||_|"] = "0"'
MUTANT = 'digit[" _ | ||_|"] = "9"'


def run_validator(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", "bin/validate_one_exercise", EXERCISE],
        cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        check=False,
    )


def test_count(output: str) -> int:
    counts = [int(value) for value in re.findall(r"(?m)^1\.\.(\d+)$", output)]
    return max(counts, default=0)


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="ocr-mutation-") as temp:
        scratch = Path(temp) / "repo"
        copytree(ROOT, scratch, ignore=ignore_patterns(".git", "__pycache__"))
        baseline = run_validator(scratch)
        print("=== canonical reference ===")
        print(baseline.stdout)
        if baseline.returncode != 0:
            raise SystemExit("Canonical reference did not pass; mutant result is inconclusive.")
        if test_count(baseline.stdout) == 0:
            raise SystemExit("Validator reported zero Bats tests.")

        config = json.loads((scratch / EXERCISE / ".meta" / "config.json").read_text())
        example_path = config["files"]["example"][0]
        solution_path = config["files"]["solution"][0]
        test_path = config["files"]["test"][0]
        for required in (example_path, solution_path, test_path):
            if not (scratch / EXERCISE / required).is_file():
                raise SystemExit(f"Missing configured exercise file: {required}")
        reference = scratch / EXERCISE / example_path
        source = reference.read_text()
        if source.count(OLD) != 1:
            raise SystemExit("Expected exactly one zero mapping to mutate.")
        reference.write_text(source.replace(OLD, MUTANT, 1))

        mutated = run_validator(scratch)
        print("=== mutated reference ===")
        print(mutated.stdout)
        if mutated.returncode == 0:
            raise SystemExit("Mutant survived: the existing tests did not reject it.")
        if "not ok" not in mutated.stdout:
            raise SystemExit("Validator failed, but no failing Bats assertion was observed.")
        print("PASS: Recognizes 0 rejects the temporary mutant; repository files were untouched.")


if __name__ == "__main__":
    main()
