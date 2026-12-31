# Question 1: Warehouse Package Groups

# An Amazon warehouse stores packages on a conveyor belt. Each package has a category represented by an integer.

# For operational efficiency, the warehouse wants to identify the longest continuous group of packages that contains at most two different categories.

# Given an integer array packages, return the length of the longest continuous subarray containing no more than two distinct package categories.

# Function description

# Complete the function:

# def longestPackageGroup(packages):

# The function accepts:

# int packages[n]: the categories of packages on the conveyor belt

# The function must return:

# int: the maximum number of continuous packages containing at most two categories
# Example 1

# Input:

# packages = [1, 2, 1]

# Output:

# 3

# Explanation:

# The entire continuous group:

# [1, 2, 1]

# contains only two categories: 1 and 2.

# Therefore, the maximum group length is 3.

# Example 2

# Input:

# packages = [1, 2, 3, 2, 2]

# Output:

# 4

# Explanation:

# The longest valid continuous group is:

# [2, 3, 2, 2]

# It contains only two categories: 2 and 3.

# Its length is 4.

# The entire array is invalid because it contains three different categories: 1, 2, and 3.

# Example 3

# Input:

# packages = [4, 4, 4, 4]

# Output:

# 4

# Explanation:

# The entire array contains only one category, so all four packages can be included.

# Input format
# The first line contains an integer n, the number of packages.
# The second line contains n space-separated integers representing package categories.

# Example input:

# 5
# 1 2 3 2 2
# Output format

# Print one integer representing the length of the longest valid continuous group.

# Example output:

# 4


def answer(n):
    temp={}
    left=0
    
    maxrange=0
    for right in range(len(n)):
        temp[n[right]]=temp.get(n[right],0)+1
        while(len(temp)>2):
            leftele=n[left]
            temp[leftele]-=1
            
            if temp[leftele]==0:
                del temp[leftele]
            left+=1
        currentlength=right-left+1
        maxrange=max(maxrange,currentlength)
    return maxrange
print(answer([1, 2, 3, 2, 2]))
