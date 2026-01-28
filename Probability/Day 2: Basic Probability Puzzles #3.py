from fractions import Fraction

p = (
    Fraction(4,7) * Fraction(5,9) * Fraction(1,2) +  # X red, Y red, Z black
    Fraction(4,7) * Fraction(4,9) * Fraction(1,2) +  # X red, Y black, Z red
    Fraction(3,7) * Fraction(5,9) * Fraction(1,2)    # X black, Y red, Z red
)

print(f"{p.numerator}/{p.denominator}")
