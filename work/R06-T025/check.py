#!/usr/bin/env python3
"""Validate anagram behavior, then measure encode in-process at three sizes."""
from pathlib import Path
from shutil import copytree, ignore_patterns
import re
import statistics
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
EXERCISE = "exercises/practice/anagram"
REPETITIONS = 5
LOOP_COUNT = 2000
SIZES = (32, 128, 512)


def run_validator(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", "bin/validate_one_exercise", EXERCISE],
        cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        check=False,
    )


def count_tests(output: str) -> int:
    matches = re.findall(r"(?m)^1\.\.(\d+)$", output)
    return max(map(int, matches), default=0)


def benchmark(root: Path, word: str) -> int:
    program = r'''
BEGIN {
    PROCINFO["sorted_in"] = "@val_str_asc"
    start = systime()
    for (r = 0; r < loops; r++)
        result = encode(word)
    print systime() - start
}
function encode(word,    letters, i, encoded) {
    split(word, letters, "")
    for (i in letters)
        encoded = encoded letters[i]
    return encoded
}
'''
    run = subprocess.run(
        ["gawk", "-v", f"word={word}", "-v", f"loops={LOOP_COUNT}", program],
        cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        check=False,
    )
    if run.returncode != 0:
        raise SystemExit(f"gawk benchmark failed: {run.stderr}")
    return int(run.stdout.strip())


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="anagram-benchmark-") as temp:
        scratch = Path(temp) / "repo"
        copytree(ROOT, scratch, ignore=ignore_patterns(".git", "__pycache__"))
        checked = run_validator(scratch)
        print("=== correctness suite ===")
        print(checked.stdout)
        if checked.returncode != 0 or count_tests(checked.stdout) == 0:
            raise SystemExit("Correctness suite failed or reported zero tests.")

        print("=== encode timing: seconds for 2,000 calls per repetition ===")
        for size in SIZES:
            word = ("abcdefghijklmnopqrstuvwxyz" * ((size + 25) // 26))[:size]
            samples = [benchmark(scratch, word) for _ in range(REPETITIONS)]
            print(f"length={size}: samples={samples}; median={statistics.median(samples)} s")
        print("Timing excludes process startup; systime() has one-second resolution.")


if __name__ == "__main__":
    main()
