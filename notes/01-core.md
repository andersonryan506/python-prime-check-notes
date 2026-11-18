# Check primality by trial division: implementation

## What the example does

Test divisors only through the integer square root. This is appropriate for small educational inputs, not large cryptographic primes.

The public function is `solve(value)`. The JSON input contract can be seen in this concrete example:

```json
97
```

Expected result:

```json
true
```

Run `python3 example.py` for the Python representation of the result. `solution.py` contains the full implementation and can also be imported by another script.

## Scope

The function implements exactly the behavior described above. It does not perform network or filesystem access. Python exceptions indicate unsupported input; the next lesson turns them into a command-line error response. Review the limitations before reusing it in an application.
