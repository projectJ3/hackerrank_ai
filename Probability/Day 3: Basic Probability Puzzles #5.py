# There are 10 people about to sit down around a round table. Find the probability that 2 particular people will sit next to one another.


#This is a permutation and combination problem which includes
#adjacency, circular permutation.

from fractions import Fraction

def probability_adjacent_circular(n):
    if n < 2:
        return Fraction(0, 1)
    return Fraction(2, n - 1)


n = 10
p = probability_adjacent_circular(n)
print(f"{p.numerator}/{p.denominator}")
