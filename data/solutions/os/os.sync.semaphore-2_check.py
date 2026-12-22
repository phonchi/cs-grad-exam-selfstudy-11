import re
from pathlib import Path
from threading import Semaphore


def remaining_connections(initial_available):
    available = Semaphore(initial_available)
    for _ in range(2):
        if not available.acquire(blocking=False):
            raise AssertionError("Both acquisitions must succeed")
    available.release()

    remaining = 0
    while available.acquire(blocking=False):
        remaining += 1
    return remaining


markdown = Path(__file__).with_name("os.sync.semaphore-2.md").read_text(encoding="utf-8")
answer = markdown.split("## 答案", 1)[1].split("## 常見錯誤", 1)[0].strip()
match = re.match(r"\$(\d+)\$（初值為 \$(\d+)\$", answer)
assert match, answer
reported, initial = map(int, match.groups())
assert initial == 4
assert remaining_connections(initial) == reported == 3
# Alternative interpretation: one connection was already in use initially.
assert remaining_connections(3) == 2
print("OK os.sync.semaphore-2")
