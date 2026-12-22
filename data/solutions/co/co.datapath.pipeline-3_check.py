delays_ps = (100, 50, 100, 200, 80)
# Search for the first integral period meeting all stage timing constraints.
period_ps = next(
    period for period in range(1, sum(delays_ps) + 1)
    if all(period >= delay for delay in delays_ps)
)
assert period_ps == 200
assert any(period_ps - 1 < delay for delay in delays_ps)
print("OK co.datapath.pipeline-3")
