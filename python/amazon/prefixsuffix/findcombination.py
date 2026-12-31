# Question 3: Continuous Sales Target

# Amazon records the net sales value processed during each hour. A positive value represents successful sales, while a negative value represents refunds or cancellations.

# The finance team wants to know how many continuous periods have a total net sales value exactly equal to a given target.

# Given an integer array hourlySales and an integer target, return the total number of continuous subarrays whose sum equals target.

# A continuous subarray consists of consecutive elements from the original array.

# Function description

# Complete the function:

# def countTargetSalesPeriods(hourlySales, target):

# The function accepts:

# int hourlySales[n]: net sales recorded during each hour
# int target: the required total net sales value

# The function must return:

# int: the number of continuous periods whose total equals target
# Example 1

# Input:

# hourlySales = [1, 1, 1]
# target = 2

# Output:

# 2

# Explanation:

# There are two continuous periods with a total of 2:

# Indices 0 to 1: [1, 1] → 1 + 1 = 2
# Indices 1 to 2: [1, 1] → 1 + 1 = 2

# Therefore, the output is 2.

# Example 2

# Input:

# hourlySales = [2, -1, 2, 3, -2]
# target = 3

# Output:

# 3

# Explanation:

# There are three continuous periods with a total of 3:

# Indices 0 to 2: [2, -1, 2] → 2 - 1 + 2 = 3
# Indices 3 to 3: [3] → 3
# Indices 2 to 4: [2, 3, -2] → 2 + 3 - 2 = 3

# Therefore, the output is 3.

# Example 3

# Input:

# hourlySales = [0, 0, 0]
# target = 0

# Output:

# 6

# Explanation:

# Every continuous period has a total of 0.

# The valid periods are:

# [0] at index 0
# [0] at index 1
# [0] at index 2
# [0, 0] from indices 0 to 1
# [0, 0] from indices 1 to 2
# [0, 0, 0] from indices 0 to 2

# Therefore, the output is 6.

# Example 4

# Input:

# hourlySales = [5, -2, 4]
# target = 10

# Output:

# 0

# Explanation:

# The possible continuous periods have sums:

# [5] → 5
# [-2] → -2
# [4] → 4
# [5, -2] → 3
# [-2, 4] → 2
# [5, -2, 4] → 7

# None of them equals 10, so the output is 0.

# Example input
# 5
# 2 -1 2 3 -2
# 3
# Example output
# 3
# Input format
# The first line contains an integer n, the number of hourly records.
# The second line contains n space-separated integers representing hourlySales.
# The third line contains an integer target.
# Output format

# Print one integer representing the number of continuous periods whose total equals target.

# Constraints
# 1 ≤ n ≤ 100000
# -10000 ≤ hourlySales[i] ≤ 10000
# -10^9 ≤ target ≤ 10^9

# Your solution must handle negative values and zero values correctly.

# Python starter code
# def countTargetSalesPeriods(hourlySales, target):
#     # Write your code here
#     pass


# n = int(input())
# hourlySales = list(map(int, input().split()))
# target = int(input())

# print(countTargetSalesPeriods(hourlySales, target))

# Now provide:

# Your approach
# The algorithm or pattern you identified
# Time complexity
# Space complexity
# Important edge cases
# Your Python code

# def countTargetSalesPeriods(hourlySales, target):
#     # Write your code here
#     combinationcount=0
#     for i in range(len(hourlySales)):
#         sum=0
#         for j in range(i,len(hourlySales)):
#             sum+=hourlySales[j]
#             if sum==target:
#                 combinationcount+=1
#                 break
            
#     return combinationcount

def countTargetSalesPeriods(hourlySales, target):
    # Write your code here
    combinationcount=0
    currentsum=0
    temp={0:1}
    for i in range(len(hourlySales)):
        currentsum+=hourlySales[i]
        remain=currentsum-target
        if remain in temp:
            combinationcount+=temp[remain]
        temp[currentsum]=temp.get(currentsum,0)+1
    return combinationcount
n = int(input())
hourlySales = [2, -1, 2, 3, -2]
target = 3

print(countTargetSalesPeriods(hourlySales, target))

