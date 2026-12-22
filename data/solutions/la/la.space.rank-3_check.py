import sympy as sp

# A representative reduced row-echelon matrix with the given shape and rank.
matrix = sp.zeros(5, 7)
matrix[:4, :4] = sp.eye(4)
matrix[:4, 4:] = sp.Matrix([[1, 2, 0], [0, 1, 1], [2, 0, 1], [1, 1, 2]])
assert matrix.shape == (5, 7)
assert matrix.rank() == 4
_, pivots = matrix.rref()
assert len(set(range(matrix.cols)) - set(pivots)) == 3
basis = matrix.nullspace()
assert len(basis) == 3
assert all(matrix * vector == sp.zeros(5, 1) for vector in basis)
print("OK la.space.rank-3")
