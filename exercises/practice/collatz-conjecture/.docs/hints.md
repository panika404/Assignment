# AWK field values and numeric coercion

The reference reads the input through `$1`. AWK fields are text values, but when a field is used in a numeric comparison or arithmetic expression, AWK applies its numeric-string conversion rules.

Try this executable micro-example:

```sh
gawk 'BEGIN { field = "16"; print field / 2 }'
```

Expected output:

```text
8
```

Here the string value `"16"` is converted for the division. In the Collatz reference, the same rule lets `$1` participate in `$1 < 1`, modulo, and arithmetic without an explicit conversion function. Do not confuse numeric coercion with input validation: a value that is not a valid positive integer still needs deliberate handling if an exercise requires stricter validation.

Language reference: [GNU awk manual — Conversion of Strings and Numbers](https://www.gnu.org/software/gawk/manual/html_node/Strings-And-Numbers.html).
