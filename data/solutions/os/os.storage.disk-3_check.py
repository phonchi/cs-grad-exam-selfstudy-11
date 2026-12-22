from fractions import Fraction

rpm = 5400
sectors = 40
sector_bytes = 512
rotation_seconds = Fraction(60, rpm)
rate_bytes = sectors * sector_bytes / rotation_seconds
rate_kb = rate_bytes / 1024
assert rate_bytes == 1843200
assert rate_kb == 1800
print("OK os.storage.disk-3")
