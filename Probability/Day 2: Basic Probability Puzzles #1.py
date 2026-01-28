# In a single toss of  fair (evenly-weighted) -sided dice, 
# find the probability of that their sum will be at most 9.

def func():
    # Count favorable outcomes
    favorable = 0
    
    # Iterate through all possible dice combinations
    for die1 in range(1, 7):  # First die: 1-6
        for die2 in range(1, 7):  # Second die: 1-6
            if die1 + die2 <= 9:
                favorable += 1
    
    # Total possible outcomes
    total = 6 * 6
    
    # Simplify the fraction
    from math import gcd
    divisor = gcd(favorable, total)
    numerator = favorable // divisor
    denominator = total // divisor
    
    print(f"{numerator}/{denominator}")

func()
