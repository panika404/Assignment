#!/usr/bin/env python3
"""Check that the suffix refactor preserves the reference's tested behavior."""
from pathlib import Path
from shutil import copytree, ignore_patterns
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
EXERCISE = "exercises/practice/line-up"
REFACTORED = """{
    print $1 ", you are the " $2 suffix($2) " customer we serve today. Thank you!"
}

function suffix(number, last_two, last_digit) {
    # The 11th, 12th, and 13th are exceptions to the final-digit rule.
    last_two = substr(number, length(number) - 1)
    if (last_two >= 11 && last_two <= 13)
        return "th"

    last_digit = substr(number, length(number))
    if (last_digit == 1)
        return "st"
    if (last_digit == 2)
        return "nd"
    if (last_digit == 3)
        return "rd"
    return "th"
}
"""


def validate(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["bash", "bin/validate_one_exercise", EXERCISE],
        cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        check=False,
    )


def count_tests(output: str) -> int:
    found = re.findall(r"(?m)^1[.][.]([0-9]+)$", output)
    return max(map(int, found), default=0)


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="line-up-check-") as temp:
        scratch = Path(temp) / "repo"
        copytree(ROOT, scratch, ignore=ignore_patterns(".git", "__pycache__"))
        before = validate(scratch)
        print("=== original reference ===")
        print(before.stdout)
        if before.returncode != 0 or count_tests(before.stdout) == 0:
            raise SystemExit("Original reference failed or reported zero tests.")

        ref = scratch / EXERCISE / ".meta" / "example.awk"
        ref.write_text(REFACTORED)
        after = validate(scratch)
        print("=== refactored reference ===")
        print(after.stdout)
        if after.returncode != 0 or count_tests(after.stdout) != count_tests(before.stdout):
            raise SystemExit("Refactored reference failed or ran a different test count.")
        print("PASS: original and refactored references pass the same nonzero test set.")


if __name__ == "__main__":
    main()
