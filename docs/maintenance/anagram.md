# Anagram reference: cost of encode

The reference lowercases the key and each candidate, then calls `encode`. For a word of length `n`, `split(word, letters, "")` creates `n` character entries. The reference sets `PROCINFO["sorted_in"] = "@val_str_asc"`, so iterating the array visits characters in value-sorted order. That ordering is the dominant non-linear part (typically `O(n log n))); the loop then concatenates the ordered characters.

## Reproducible measurement

Run:

```sh
python3 work/R06-T025/check.py
```

The script first validates the reference against the enabled Bats suite. It then benchmarks three valid word lengths (32, 128, and 512 characters), with five repetitions per length. The timed region is the repeated `encode` loop inside one gawk process, so process startup is outside the measured interval. It reports the median for each size.

The timing uses AWK's `systime()` clock, whose one-second resolution is coarse; short runs may report zero seconds. Increase the repetition count in the script if that happens on the target machine. Results depend on the gawk build and host, and should be treated as measurements rather than a universal performance claim.

Correctness is checked before timing. The existing exercise tests cover no matches, two anagrams, and rejection of anagram subsets. The learner solution stub is not changed.
