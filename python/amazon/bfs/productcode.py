# BFS Problem 3: Product Code Transformation

# Amazon uses three-letter product codes. A product code can be changed into another valid product code by changing exactly one character at a time.

# You are given:

# A starting code beginCode
# A target code endCode
# A list of valid product codes validCodes

# Every intermediate code must exist in validCodes.

# Return the number of codes in the shortest valid transformation sequence, including both the starting and target codes.

# If the transformation is impossible, return 0.

# Example 1

# Input:

# beginCode = "hit"
# endCode = "cog"

# validCodes = [
#     "hot",
#     "dot",
#     "dog",
#     "lot",
#     "log",
#     "cog"
# ]

# Output:

# 5

# Explanation:

# One shortest transformation is:

# hit → hot → dot → dog → cog

# The sequence contains five codes, so the answer is 5.

# Only one character changes during each step:

# hit → hot  : i changes to o
# hot → dot  : h changes to d
# dot → dog  : t changes to g
# dog → cog  : d changes to c

# from collections import deque


# def minimumCodeTransformation(beginCode, endCode, validCodes):
#     valid_set = set(validCodes)

#     # The target must be a valid code
#     if endCode not in valid_set:
#         return 0

#     # (current_code, sequence_length)
#     queue = deque([(beginCode, 1)])

#     while queue:
#         current_code, length = queue.popleft()

#         if current_code == endCode:
#             return length

#         # Try changing every character position
#         for index in range(len(current_code)):

#             # Try every lowercase English letter
#             for character in "abcdefghijklmnopqrstuvwxyz":

#                 if character == current_code[index]:
#                     continue

#                 new_code = (
#                     current_code[:index]
#                     + character
#                     + current_code[index + 1:]
#                 )

#                 if new_code in valid_set:
#                     valid_set.remove(new_code)
#                     queue.append((new_code, length + 1))

#     return 0

beginCode = "hit"
print(beginCode[:0])
endCode = "cog"

validCodes = [
    "hot",
    "dot",
    "dog",
    "lot",
    "log",
    "cog"
]

# print(minimumCodeTransformation(beginCode,endCode,validCodes))