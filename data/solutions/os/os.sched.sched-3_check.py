from collections import deque

burst = {1: 12, 2: 8, 3: 5, 4: 10, 5: 7}
priority = {1: 2, 2: 1, 3: 4, 4: 5, 5: 3}


def nonpreemptive(key):
    time = 0
    intervals = []
    for process in sorted(burst, key=key):
        end = time + burst[process]
        intervals.append((process, time, end))
        time = end
    return intervals


assert nonpreemptive(burst.get) == [
    (3, 0, 5), (5, 5, 12), (2, 12, 20), (4, 20, 30), (1, 30, 42)]
assert nonpreemptive(priority.get) == [
    (2, 0, 8), (1, 8, 20), (5, 20, 27), (3, 27, 32), (4, 32, 42)]

# Simulate RR one millisecond at a time.
remaining = burst.copy()
queue = deque(burst)
timeline = []
while queue:
    process = queue.popleft()
    for _ in range(5):
        timeline.append(process)
        remaining[process] -= 1
        if remaining[process] == 0:
            break
    if remaining[process]:
        queue.append(process)

rr = []
for time, process in enumerate(timeline):
    if not rr or rr[-1][0] != process:
        rr.append((process, time, time + 1))
    else:
        rr[-1] = (process, rr[-1][1], time + 1)
assert rr == [
    (1, 0, 5), (2, 5, 10), (3, 10, 15), (4, 15, 20), (5, 20, 25),
    (1, 25, 30), (2, 30, 33), (4, 33, 38), (5, 38, 40), (1, 40, 42)]
assert len(timeline) == 42
assert all(timeline.count(process) == length for process, length in burst.items())
print("OK os.sched.sched-3")
