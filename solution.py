import math

def solve(value):
    return value >= 2 and all(value % divisor for divisor in range(2, math.isqrt(value)+1))
