#!/usr/bin/env python3
"""Compare exponentiation reference with a repeated-doubling alternative."""
from pathlib import Path
from shutil import copytree, ignore_patterns
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
EXERCISE = "exercises/practice/grains"
ALT = Path(__file__).with_name("alternative.awk")
CASES = ["1", "2", "3", "4", "16", "32", "64", "0", "-1", "65", "total"]


def run_validator(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", "bin/validate_one_exercise", EXERCISE], cwd=root,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )


def count_tests(output: str) -> int:
    matches = re.findall(r"(?m)^1\.\.(\d+)$", output)
    return max(map(int, matches), default=0)


def execute(root: Path, program: Path, value: str) -> subprocess.CompletedProcess[str]:
    command = ["gawk"]
    if value == "total":
        command.append("-M")
    command += ["-f", str(program)]
    return subprocess.run(command, cwd=root, input=value + "\n", text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def main() -> None:
    if not ALT.is_file():
        raise SystemExit("Missing work/R06-T026/alternative.awk")
    with tempfile.TemporaryDirectory(prefix="grains-approaches-") as temp:
        scratch = Path(temp) / "repo"
        copytree(ROOT, scratch, ignore=ignore_patterns(".git", "__pycache__"))
        suite = run_validator(scratch)
        print("=== enabled exercise tests ===")
        print(suite.stdout)
        if suite.returncode != 0 or count_tests(suite.stdout) == 0:
            raise SystemExit("Reference validation failed or reported zero tests.")

        reference = scratch / EXERCISE / ".meta" / "example.awk"
        alternative = ALT
        for value in CASES:
            expected = execute(scratch, reference, value)
            actual = execute(scratch, alternative, value)
            if (expected.returncode, expected.stdout, expected.stderr) != (
                actual.returncode, actual.stdout, actual.stderr
            ):
                raise SystemExit(f"Approaches disagree for input {value!r}")
            print(f"PASS input={value!r}: exit={actual.returncode}, stdout={actual.stdout.strip()!r}")
        print("PASS: both approaches agree for squares 1, 2, 3 and all listed enabled-test inputs.")


if __name__ == "__main__":
    main()
