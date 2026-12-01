# Choosing an approach for the grains exercise

There are two useful ways to represent the doubling rule:

- **Exponentiation (reference):** calculate the square directly as `2 ^ (square - 1)`. For square 3, this is `2 ^ 2 = 4`. It is compact and expresses the mathematical rule directly.
- **Repeated doubling (alternative):** start with one grain and multiply by two once for each move from square 1 to the requested square. For square 3: start at 1, double to 2, then double to 4. This mirrors the board's progression and makes each step explicit.

The direct formula is shorter; the loop makes the recurrence visible and is easy to extend with per-square tracing. Both approaches must preserve the valid range and use arbitrary-precision arithmetic for the board total.
