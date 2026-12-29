allocation = [(0, 6, 3, 2), (0, 0, 1, 2), (0, 0, 1, 4),
              (1, 0, 0, 0), (1, 3, 5, 4)]
maximum = [(0, 6, 5, 2), (2, 0, 3, 2), (2, 6, 5, 6),
           (1, 7, 5, 0), (2, 3, 5, 7)]
available = (1, 5, 2, 0)
work = available
pending = set(range(len(allocation)))
sequence = []
history = []
round_ends = []
while pending:
    for i in range(len(allocation)):
        if i not in pending:
            continue
        need = tuple(m - a for m, a in zip(maximum[i], allocation[i]))
        if all(n <= w for n, w in zip(need, work)):
            # Borrow the outstanding need, then release the full maximum.
            work = tuple(w - n + m for w, n, m in zip(work, need, maximum[i]))
            pending.remove(i)
            sequence.append(i)
            history.append(work)
    assert not round_ends or work != round_ends[-1]
    round_ends.append(work)

assert sequence == [0, 3, 1, 2, 4]
assert history == [(1, 11, 5, 2), (2, 11, 5, 2), (2, 11, 6, 4),
                   (2, 11, 7, 8), (3, 14, 12, 12)]
assert round_ends == [(2, 11, 5, 2), (3, 14, 12, 12)]
assert work == tuple(a + sum(col) for a, col in zip(available, zip(*allocation)))

# 圖上的數字要和答案一致
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools/site"))
from figure_blocks import blocks
figs = blocks(__file__.replace("_check.py", ".md"), "解答")
rows = figs[0][2]
cells = lambda row: [c.strip() for c in row.split("|")[1].split(",")]
done = {}
for r in rows:
    for i, c in enumerate(cells(r)):
        if c.endswith("*"):
            done[int(c[1])] = i
assert [done[k] for k in sorted(done)] == sequence
assert [c for c in cells(rows[0]) if c.endswith("!")] == ["缺 A!", "缺 A!", "缺 D!"]

print("OK os.deadlock.deadlock-3")
