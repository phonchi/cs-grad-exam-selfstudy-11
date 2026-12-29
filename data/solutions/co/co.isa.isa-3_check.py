base = 0xF0008000
labels = {}
for index, label in enumerate(("", "", "", "ELSE", "DONE")):
    if label:
        labels[label] = base + 4 * index
assert labels == {"ELSE": 0xF000800C, "DONE": 0xF0008010}

branch_pc = base + 4
branch_field, remainder = divmod(labels["ELSE"] - (branch_pc + 4), 4)
assert remainder == 0 and branch_field == 1
assert branch_pc + 4 + 4 * branch_field == labels["ELSE"]

jump_pc = base + 8
jump_field = (labels["DONE"] >> 2) & ((1 << 26) - 1)
assert jump_field == 0x0002004
assert ((jump_pc + 4) & 0xF0000000) | (jump_field << 2) == labels["DONE"]

# 圖上的數字要和答案一致
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools/site"))
from figure_blocks import blocks
figs = blocks(__file__.replace("_check.py", ".md"), "解答")
rows = figs[0][2]
text = " ".join(rows)
for i in range(5):
    assert f"{base + 4 * i:08X}" in text
assert f"ELSE {labels['ELSE']:08X}" in text and f"DONE {labels['DONE']:08X}" in text and f"位移 {branch_field} " in text

print("OK co.isa.isa-3")
