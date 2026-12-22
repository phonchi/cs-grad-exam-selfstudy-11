from fractions import Fraction

# Generate terms directly from the original recurrence.
terms = [1, 4]
for n in range(2, 51):
    terms.append(4 * terms[n - 1] - 3 * terms[n - 2] + 2**n + n + 3)

# Compare against the closed form in the answer using exact arithmetic.
for n, actual in enumerate(terms):
    closed_form = Fraction(39 * 3**n + 1 - 20*n - 2*n*n, 8) - 4 * 2**n
    assert closed_form == actual, (n, closed_form, actual)
assert terms[:3] == [1, 4, 22]
print("OK dm.count.genfunc-3")
