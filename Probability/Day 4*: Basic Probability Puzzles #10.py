from fractions import Fraction

# Given probabilities
P_B = Fraction(1, 3)
P_N = Fraction(1, 5)

# Exactly one selected
result = P_B * (1 - P_N) + P_N * (1 - P_B)

# Output in A/B format
print(f"{result.numerator}/{result.denominator}")