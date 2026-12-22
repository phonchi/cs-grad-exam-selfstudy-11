from itertools import combinations, combinations_with_replacement, product

# Reducing each coordinate modulo 2 preserves both pair conditions.
points = tuple(product(range(2), repeat=3))


def integer_midpoint(p, q):
    return all((x + y) % 2 == 0 for x, y in zip(p, q))


def even_total(p, q):
    return (sum(p) + sum(q)) % 2 == 0


def guaranteed_count(condition):
    for count in range(2, len(points) + 2):
        if all(
            any(condition(p, q) for p, q in combinations(config, 2))
            for config in combinations_with_replacement(points, count)
        ):
            return count
    raise AssertionError("No guarantee found")


assert guaranteed_count(integer_midpoint) == 9
assert guaranteed_count(even_total) == 3
print("OK dm.count.basic-3")
