from fractions import Fraction

# Bag X
white_x = 5
black_x = 4
total_x = white_x + black_x

# Bag Y
white_y = 7
black_y = 6

# Probabilities from Bag X
p_white_x = Fraction(white_x, total_x)
p_black_x = Fraction(black_x, total_x)

# Case 1: white transferred to Y
p_black_y_given_white = Fraction(black_y, white_y + black_y + 1)

# Case 2: black transferred to Y
p_black_y_given_black = Fraction(black_y + 1, white_y + black_y + 1)

# Law of Total Probability
result = (
    p_white_x * p_black_y_given_white +
    p_black_x * p_black_y_given_black
)

print(f"{result.numerator}/{result.denominator}")
