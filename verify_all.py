import random
from fractions import Fraction
rng = random.Random(20607)
for _ in range(5000):
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
    C = Fraction(rng.randint(100, 5000), 1); a0 = Fraction(rng.randint(10, 50), 100); a1 = a0 + Fraction(rng.randint(1, 49), 100)
    assert C * a1 - C * a0 == C * (a1 - a0) > 0
assert Fraction(4000, 20) - Fraction(4000, 100) == 160
print("HLTH-20607 VERIFY_ALL_PASS (5000 trials)")
