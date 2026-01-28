# Task
# For a single toss of  fair (evenly-weighted) dice, 
# find the probability that the 
# values rolled by each die will be different and their sum is 6.

def func():
    favorable = 0

    for die1 in range(1, 7):
        for die2 in range(1, 7):
            if die1 + die2 == 6 and die1 != die2: #both the condition must be true at the same time.
                favorable += 1

    total = 6 * 6

    from math import gcd
    divisor = gcd(favorable, total)

    print(f"{favorable//divisor}/{total//divisor}")

func()
