# Question 2: Delivery Package Pair

# An Amazon delivery vehicle has a maximum additional weight capacity. Before departure, the warehouse system must select exactly two packages whose combined weights equal the vehicle’s remaining capacity.

# Given an array packageWeights and an integer capacity, return the zero-based indices of two different packages whose weights add up exactly to capacity.

# You may assume that exactly one valid pair exists. A package cannot be selected twice.

# Function description

# Complete the function:

# def findPackagePair(packageWeights, capacity):

# The function accepts:

# int packageWeights[n]: the weight of each package
# int capacity: the required combined weight

# The function must return:

# list[int]: the indices of the two packages whose weights add up to capacity

# The smaller index must appear first in the returned list.

# Example 1

# Input:

# packageWeights = [20, 50, 30, 70]
# capacity = 80

# Output:

# [1, 2]

# Explanation:

# The package at index 1 weighs 50, and the package at index 2 weighs 30.

# 50 + 30 = 80

# Therefore, the answer is [1, 2].

# Example 2

# Input:

# packageWeights = [15, 25, 35, 45]
# capacity = 60

# Output:

# [0, 3]

# Explanation:

# The package at index 0 weighs 15, and the package at index 3 weighs 45.

# 15 + 45 = 60

# Although 25 + 35 also equals 60, this input would normally contain more than one valid pair. For this example, select the valid pair whose first index is smallest, giving [0, 3].

# For the official test cases, exactly one valid pair will exist.

# Example 3

# Input:

# packageWeights = [40, 40]
# capacity = 80

# Output:

# [0, 1]

# Explanation:

# Both packages have the same weight, but they are located at different indices.

# packageWeights[0] + packageWeights[1] = 40 + 40 = 80

# Therefore, both packages can be selected.

# Example 4

# Input:

# packageWeights = [90, 10, 25, 75]
# capacity = 100

# Output:

# [0, 1]

# Explanation:

# The package at index 0 weighs 90, and the package at index 1 weighs 10.

# 90 + 10 = 100

# Therefore, the function returns [0, 1].

# Input format
# The first line contains an integer n, the number of packages.
# The second line contains n space-separated integers representing package weights.
# The third line contains an integer capacity.

# Example input:

# 4
# 20 50 30 70
# 80
# Output format

# Print the two zero-based indices separated by a space.

# Example output:

# 1 2
# Constraints
# 2 ≤ n ≤ 100000
# 1 ≤ packageWeights[i] ≤ 10^9
# 2 ≤ capacity ≤ 2 × 10^9
# Exactly one valid pair exists in the official test cases.
# A package cannot be used more than once.
# Python starter code
# def findPackagePair(packageWeights, capacity):
#     # Write your code here
#     pass


# n = int(input())
# packageWeights = list(map(int, input().split()))
# capacity = int(input())

# result = findPackagePair(packageWeights, capacity)
# print(result[0], result[1])

# Now tell me:

# Your approach
# The algorithm or pattern you identified
# Time and space complexity
# Important edge cases
# Your Python code

def findPackagePair(packageWeights, capacity):
    # Write your code here
    temp={}
    for i in range(len(packageWeights)):
        if capacity-packageWeights[i] in temp.keys():
            return temp.get(capacity-packageWeights[i]),i
        temp[packageWeights[i]]=i
    return -1



n = int(input())
packageWeights = list(map(int, input().split()))
capacity = int(input())

result = findPackagePair(packageWeights, capacity)
print(result[0], result[1])