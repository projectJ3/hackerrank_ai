from fractions import Fraction

# Given values
A = Fraction(500, 3500) * Fraction(5, 1000)
B = Fraction(1000, 3500) * Fraction(8, 1000)
C = Fraction(2000, 3500) * Fraction(10, 1000)

# Bayes theorem
result = A / (A + B + C)

print(f"{result.numerator}/{result.denominator}")