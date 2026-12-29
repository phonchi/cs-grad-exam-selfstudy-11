# Enumerate byte addresses and count the distinct referenced cache blocks.
rows = 8
columns = 8000
element_bytes = 4
block_bytes = 4 * element_bytes
n_base = 0
m_base = rows * columns * element_bytes

n_blocks = set()
m_blocks = set()
for row in range(rows):
    for col in range(columns):
        n_addr = n_base + (row * columns + col) * element_bytes
        m_addr = m_base + row * columns * element_bytes
        n_blocks.add(n_addr // block_bytes)
        m_blocks.add(m_addr // block_bytes)

assert len(n_blocks) == 16000
assert len(m_blocks) == 8
assert len(n_blocks | m_blocks) == 16008

rows_count = rows
# 圖上的數字要和答案一致
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools/site"))
from figure_blocks import blocks
figs = blocks(__file__.replace("_check.py", ".md"), "解答")
rows = figs[0][2]
text = " ".join(rows)
assert f"＝ {len(n_blocks)} 塊" in text and f"＝ {len(m_blocks)} 塊" in text
assert f"區塊 {len(n_blocks) // rows_count} " in text and f"其他 {len(n_blocks) // rows_count - 1} 塊" in text

print("OK co.memory.cache-3")
