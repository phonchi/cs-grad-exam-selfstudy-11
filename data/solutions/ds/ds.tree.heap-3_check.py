import sympy as sp

# Count all possible positions, level by level, in a binary tree.
h = sp.symbols("h", integer=True, nonnegative=True)
i = sp.symbols("i", integer=True, nonnegative=True)
total = sp.summation(2**i, (i, 0, h))
assert sp.simplify(total - (2**(h + 1) - 1)) == 0
for height in range(16):
    nodes = 1
    for _ in range(height):
        nodes = 2 * nodes + 1
    assert nodes == 2**(height + 1) - 1
print("OK ds.tree.heap-3")
