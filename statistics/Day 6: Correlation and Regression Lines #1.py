import math

# Regression of y on x: ax + by + c = 0
a1, b1, c1 = 3, 4, 8

# Regression of x on y: dx + ey + f = 0
a2, b2, c2 = 4, 3, 7

# slope of y on x
b_yx = -a1 / b1

# slope of x on y
b_xy = -b2 / a2

# correlation coefficient
r = math.sqrt(b_xy * b_yx)

# sign logic
if b_xy < 0 and b_yx < 0:
    r = -r

print(f"{r:.2f}")
