delays_ps = (100, 50, 100, 200, 80)
# Search for the first integral period meeting all stage timing constraints.
period_ps = next(
    period for period in range(1, sum(delays_ps) + 1)
    if all(period >= delay for delay in delays_ps)
)
assert period_ps == 200
assert any(period_ps - 1 < delay for delay in delays_ps)

# 圖上的數字要和答案一致
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "tools/site"))
from figure_blocks import blocks
figs = blocks(__file__.replace("_check.py", ".md"), "解答")
rows = figs[0][2]
text = " ".join(rows)
node = {r.split()[1]: r.split("|") for r in rows if r.startswith("n ")}
wide = lambda k: float(node[k][1].split(",")[2])
value = lambda k: float(node[k][2].split("/")[-1].split()[0].replace(",", ""))
assert tuple(value(k) for k in "abcde") == delays_ps
assert all(wide(k) == 1.2 * value(k) for k in "abcde")
assert all(wide(k) + wide(k + "2") == 1.2 * period_ps for k in "abce") and wide("d") == 1.2 * period_ps

print("OK co.datapath.pipeline-3")
