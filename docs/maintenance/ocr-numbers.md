# OCR Numbers reference mutation check

## Mutant

The scratch mutation changes the reference mapping for the glyph ` _ | ||_| ` (the digit zero) from `0` to `9`. This is a behavioral mutation, not a formatting change. The canonical `.meta/example.awk` is not modified by the check.

## Smallest rejecting existing case

The existing **Recognizes 0** case is the smallest input: one three-column glyph represented by four rows. The expected output is `0`; the mutant produces `9`, so the assertion rejects it.

## Expected behavior

A correctly recognized zero must be emitted as `0`. Unrecognized but correctly sized glyphs must remain `?`. The check copies the repository into a temporary directory, validates the untouched reference, mutates only the temporary reference, then confirms the validator fails on the existing zero case.

## Reproduction

Run:

```sh
python3 work/R06-T023/check.py
```

The script reports the baseline and mutant validator output and exits unsuccessfully if the baseline fails, the mutant survives, or no Bats tests are discovered. Test execution depends on the repository's `jq`, `bats-core`, and `gawk` prerequisites.
