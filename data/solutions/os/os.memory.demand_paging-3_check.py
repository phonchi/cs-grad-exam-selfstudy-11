from itertools import product


def count_restarts(operand_pages):
    # Page 0 contains the already resident instruction.
    resident = {0}
    restarts = 0
    while True:
        for page in operand_pages:
            if page not in resident:
                resident.add(page)
                restarts += 1
                break  # Restart from the first operand.
        else:
            return restarts


# Three operands can reference either the instruction page or any of
# three initially absent data pages.
maximum = max(count_restarts(pages) for pages in product(range(4), repeat=3))
assert maximum == 3
attempts = maximum + 1  # 初次執行加上每次重新啟動
assert attempts == 4
assert count_restarts((1, 2, 3)) == 3

# 圖上的數字要和答案一致
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools/site"))
from figure_blocks import blocks
figs = blocks(__file__.replace("_check.py", ".md"), "解答")
rows = figs[0][2]
cells = lambda row: [c.strip() for c in row.split("|")[1].split(",")]
assert len(rows) == attempts and sum(r.count("缺頁") for r in rows) == maximum
assert all(cells(r).index("缺頁!") == i + 1 for i, r in enumerate(rows[:-1]))

print("OK os.memory.demand_paging-3")
