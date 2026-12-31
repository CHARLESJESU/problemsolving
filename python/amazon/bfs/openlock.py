# BFS Problem: Open the Lock

# LeetCode 752 — Open the Lock (Medium)

# You have a lock containing four circular wheels. Each wheel contains digits from 0 to 9.

# The initial lock combination is:

# "0000"

# For each move, you can rotate exactly one wheel:

# Forward: 0 → 1 → 2 → ... → 9 → 0
# Backward: 0 → 9 → 8 → ... → 1 → 0

# You are also given a list of blocked combinations called deadends. If the lock displays one of these combinations, you cannot continue rotating it.

# Given a target combination, return the minimum number of moves required to reach the target.

# Return -1 if the target cannot be reached.

# Example 1

# Input:

# deadends = ["0201", "0101", "0102", "1212", "2002"]
# target = "0202"

# Output:

# 6

# Explanation:

# One shortest sequence is:

# 0000 → 1000 → 1100 → 1200 → 1201 → 1202 → 0202

# This requires six moves.

# Example 2

# Input:

# deadends = ["8888"]
# target = "0009"

# Output:

# 1

# Explanation:

# Rotate the final wheel backward:

# 0000 → 0009

from collections import deque


def openLock(deadends, target):
    blocked = set(deadends)
    start = "0000"

    if start in blocked:
        return -1

    if start == target:
        return 0

    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        current_code, moves = queue.popleft()

        if current_code == target:
            return moves

        for index in range(4):
            current_digit = int(current_code[index])

            for change in (1, -1):
                new_digit = (current_digit + change) % 10

                new_code = (
                    current_code[:index]
                    + str(new_digit)
                    + current_code[index + 1:]
                )

                if (
                    new_code not in blocked
                    and new_code not in visited
                ):
                    visited.add(new_code)
                    queue.append((new_code, moves + 1))

    return -1

deadends = [
    "8887", "8889", "8878", "8898",
    "8788", "8988", "7888", "9888"
]
target = "8888"