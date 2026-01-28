from fractions import Fraction
from math import comb

# Bag 1 probabilities
p_bag1_red = Fraction(4, 9)
p_bag1_black = Fraction(5, 9)

# Bag 2 combinations
total_pairs_bag2 = comb(10, 2)

# Case 1: Bag1 red, Bag2 two blacks
p_bag2_two_black = Fraction(comb(7, 2), total_pairs_bag2)
case1 = p_bag1_red * p_bag2_two_black

# Case 2: Bag1 black, Bag2 one red and one black
p_bag2_one_red_one_black = Fraction(comb(3, 1) * comb(7, 1), total_pairs_bag2)
case2 = p_bag1_black * p_bag2_one_red_one_black

# Final probability
result = case1 + case2

# Output in A/B form
print(f"{result.numerator}/{result.denominator}")
