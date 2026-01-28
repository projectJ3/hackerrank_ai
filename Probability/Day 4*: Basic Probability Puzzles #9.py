from fractions import Fraction

ans = 1 - Fraction(11,12)*Fraction(14,15)*Fraction(9,10)
print(f"{ans.numerator}/{ans.denominator}")