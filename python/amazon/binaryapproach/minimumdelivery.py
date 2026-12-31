# Question 6: Minimum Delivery Vehicle Capacity

# Amazon must deliver packages from a fulfillment center within days days.

# The packages are arranged on a conveyor belt in a fixed order. The weight of each package is stored in packageWeights.

# Every day, packages are loaded into one delivery vehicle in their original order. The total package weight loaded on a particular day cannot exceed the vehicle’s capacity.

# A package:

# Cannot be divided.
# Cannot be skipped.
# Cannot be reordered.
# Must be delivered exactly once.

# Return the minimum vehicle capacity required to deliver all packages within the given number of days.

# Function description

# Complete the function:

# def minimumVehicleCapacity(packageWeights, days):
# Parameters
# int packageWeights[n]: weights of packages in conveyor-belt order
# int days: maximum number of days available
# Return value
# int: minimum vehicle capacity required
# Example 1

# Input:

# packageWeights = [1, 2, 3, 1, 1]
# days = 4

# Output:

# 3

# Explanation:

# With capacity 3, the packages can be delivered as:

# Day 1: [1, 2] → total weight 3
# Day 2: [3]    → total weight 3
# Day 3: [1, 1] → total weight 2

# All packages are delivered in 3 days, which is within the allowed 4 days.

# A capacity smaller than 3 is impossible because one package itself weighs 3.

# Therefore, the minimum capacity is 3.

# Example 2

# Input:

# packageWeights = [3, 2, 2, 4, 1, 4]
# days = 3

# Output:

# 6

# Explanation:

# With capacity 6, one possible delivery schedule is:

# Day 1: [3, 2] → total weight 5
# Day 2: [2, 4] → total weight 6
# Day 3: [1, 4] → total weight 5

# All packages are delivered in exactly 3 days.

# With capacity 5, the schedule would be:

# Day 1: [3, 2] → total weight 5
# Day 2: [2]    → total weight 2
# Day 3: [4, 1] → total weight 5
# Day 4: [4]    → total weight 4

# That requires 4 days, so capacity 5 is insufficient.

# Therefore, the minimum capacity is 6.

# Example 3

# Input:

# packageWeights = [5, 5, 5]
# days = 2

# Output:

# 10

# Explanation:

# With capacity 10:

# Day 1: [5, 5] → total weight 10
# Day 2: [5]    → total weight 5

# With capacity 9, each vehicle trip can carry only one package, requiring 3 days.

# Therefore, the minimum capacity is 10.

# Example 4

# Input:

# packageWeights = [4, 2, 3]
# days = 3

# Output:

# 4

# Explanation:

# Each package can be delivered on a separate day:

# Day 1: [4]
# Day 2: [2]
# Day 3: [3]

# The capacity cannot be smaller than 4, because the heaviest package weighs 4.

# Therefore, the minimum capacity is 4.

# Example input
# 6
# 3 2 2 4 1 4
# 3
# Example output
# 6
# Input format
# The first line contains an integer n, the number of packages.
# The second line contains n space-separated integers representing packageWeights.
# The third line contains an integer days.
# Output format

# Print one integer representing the minimum vehicle capacity required.

# Constraints
# 1 ≤ n ≤ 100000
# 1 ≤ days ≤ n
# 1 ≤ packageWeights[i] ≤ 100000

def minimumVehicleCapacity(packageWeights, days):
    low = max(packageWeights)
    right = sum(packageWeights)

    while low < right:
        mid = low + (right - low) // 2

        if possible(packageWeights, mid, days):
            right = mid
        else:
            low = mid + 1

    return low


def possible(packageWeights, capacity, days):
    current_weight = 0
    days_used = 1

    for package in packageWeights:
        if current_weight + package > capacity:
            days_used += 1
            current_weight = 0

        current_weight += package

    return days_used <= days


    


packageWeights = [1, 2, 3, 1, 1]
days = 4

print(minimumVehicleCapacity(packageWeights, days))