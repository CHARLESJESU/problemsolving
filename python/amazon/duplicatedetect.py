# Question 1: Duplicate Payment Detection

# Amazon’s payment-processing system records every successfully initiated payment using a unique transaction ID.

# Occasionally, because of a network retry or system error, the same transaction ID may appear more than once. The fraud-monitoring team wants to detect whether any transaction ID has been recorded previously.

# Given an array of integers transactionIds, return True if any transaction ID appears at least twice. Otherwise, return False.

# Function description

# Complete the function:

# def containsDuplicateTransaction(transactionIds):

# The function accepts:

# int transactionIds[n]: transaction IDs recorded by the payment system

# The function must return:

# bool: True if any transaction ID appears more than once; otherwise, False
# Example 1

# Input:

# transactionIds = [101, 205, 309, 101]

# Output:

# True

# Explanation:

# Transaction ID 101 appears at indices 0 and 3. Because the same ID was recorded more than once, the function returns True.

# Example 2

# Input:

# transactionIds = [501, 502, 503, 504]

# Output:

# False

# Explanation:

# Every transaction ID appears exactly once. Therefore, there is no duplicate transaction, and the function returns False.

# Example 3

# Input:

# transactionIds = [700, 700, 700]

# Output:

# True

# Explanation:

# Transaction ID 700 appears three times. A transaction only needs to appear twice to be considered a duplicate, so the function returns True.

# Example 4

# Input:

# transactionIds = [999]

# Output:

# False

# Explanation:

# There is only one transaction. It cannot have a duplicate, so the function returns False.

# Input format
# The first line contains an integer n, the number of transactions.
# The second line contains n space-separated integers representing the transaction IDs.

# Example input:

# 4
# 101 205 309 101
# Output format

# Print:

# True

# if a duplicate transaction exists. Otherwise, print:

# False

# Example output:

# True
# Constraints
# 1 ≤ n ≤ 100000
# 1 ≤ transactionIds[i] ≤ 10^9
# Python starter code
# def containsDuplicateTransaction(transactionIds):
#     # Write your code here
#     pass


# n = int(input())
# transactionIds = list(map(int, input().split()))

# print(containsDuplicateTransaction(transactionIds))

# Solve it without searching. Please provide:

# Your approach
# The algorithm or pattern you identified
# Time complexity
# Space complexity
# Important edge cases
# Your Python code

def containsDuplicateTransaction(transactionIds):
    # Write your code here
    temp=[]
    for i in range(len(transactionIds)):
        if transactionIds[i] in temp:
            return True
        temp.append(transactionIds[i])
    return False


n = int(input())
transactionIds = list(map(int, input().split()))

print(containsDuplicateTransaction(transactionIds))