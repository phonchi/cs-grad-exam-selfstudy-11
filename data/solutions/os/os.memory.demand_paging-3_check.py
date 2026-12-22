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
print("OK os.memory.demand_paging-3")
