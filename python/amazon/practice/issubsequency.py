# 1. Easy — Verify Ordered Delivery Checkpoints
# Scenario
# A delivery t is represented by the string t. A second string s contains s that must appear in the same order, but they do not need to be adjacent.
# Return True if all s appear in the required order. Otherwise, return False.
# Function
# def containsCheckpoints(s, t):


# Examples
# Input:
# s = "ace"
# t = "abcde"

# Output: True

# Explanation:
# 'a', 'c', and 'e' occur in the correct order.

# Input:
# s = "aec"
# t = "abcde"

# Output: False

# Explanation:
# Although all three characters exist, they do not appear in the required order.

# Input:
# s = ""
# t = "amazon"

# Output: True

# Constraints
# 0 <= len(s) <= 100
# 0 <= len(t) <= 10,000
# Strings contain lowercase English letters.

# Starter code
# def containsCheckpoints(s, t):    # Write your code here    pass


# Similar to: LeetCode 392 — Is Subsequence

def answer(s, t):
        s_pointer = 0

        for character in t:
            if (
                s_pointer < len(s)
                and character == s[s_pointer]   # order will be preserved
            ):
                s_pointer += 1

        return s_pointer == len(s)

print(answer("","amazon"))
