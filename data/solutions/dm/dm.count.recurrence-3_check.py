import sympy as sp

n = sp.symbols("n", integer=True, nonnegative=True)
closed_form = 2900 + 100 * 3**n + 100 * n
assert closed_form.subs(n, 0) == 3000
assert closed_form.subs(n, 1) == 3300
residual = closed_form.subs(n, n + 2) - 4 * closed_form.subs(n, n + 1) + 3 * closed_form
assert sp.simplify(residual) == -200

values = [3000, 3300]
for _ in range(20):
    values.append(4 * values[-1] - 3 * values[-2] - 200)
assert values[2] == 4000
for index, value in enumerate(values):
    assert value == closed_form.subs(n, index)
print("OK dm.count.recurrence-3")
