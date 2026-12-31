# Question 5: Minimum Loading Docks Required

# An Amazon fulfillment center schedules trucks to load packages throughout the day. Each truck occupies one loading dock from its arrival time until its departure time.

# Given a list schedules, where:

# schedules[i] = [arrivalTime, departureTime]

# return the minimum number of loading docks required so that every truck can be handled without waiting.

# If one truck departs at exactly the same time another truck arrives, the arriving truck may use the dock that just became available.

# Function description

# Complete the function:

# def minimumLoadingDocks(schedules):
# Parameters
# int schedules[n][2]: arrival and departure time of every truck
# Return value
# int: the minimum number of loading docks required
# Example 1

# Input:

# schedules = [[1, 4], [2, 5], [7, 9]]

# Output:

# 2

# Explanation:

# Truck 1 occupies a dock from time 1 to 4.
# Truck 2 arrives at time 2, while Truck 1 is still present.
# Therefore, two docks are required.
# Truck 3 arrives at time 7, after both earlier trucks have departed, so it can reuse one of the docks.

# The maximum number of trucks present simultaneously is 2.

# Example 2

# Input:

# schedules = [[1, 3], [3, 6], [6, 8]]

# Output:

# 1

# Explanation:

# The first truck departs at time 3, exactly when the second truck arrives.
# The second truck departs at time 6, exactly when the third truck arrives.
# The same dock can be reused for every truck.

# Therefore, only 1 loading dock is required.

# Example 3

# Input:

# schedules = [[1, 10], [2, 7], [3, 5], [6, 9]]

# Output:

# 3

# Explanation:

# From time 3 until time 5, the following trucks are present:

# [1, 10]
# [2, 7]
# [3, 5]

# Therefore, at least three docks are required.

# At time 6, the third truck has departed, so the truck scheduled for [6, 9] can reuse its dock. The number of simultaneously occupied docks never exceeds 3.

# Example 4

# Input:

# schedules = [[8, 12]]

# Output:

# 1

# Explanation:

# There is only one truck, so exactly one loading dock is required.

# Example input
# 4
# 1 10
# 2 7
# 3 5
# 6 9
# Example output
# 3
# Input format
# The first line contains an integer n, the number of trucks.
# The next n lines each contain two space-separated integers:
# arrivalTime departureTime
# Output format

# Print one integer representing the minimum number of loading docks required.

# Constraints
# 1 ≤ n ≤ 100000
# 0 ≤ arrivalTime < departureTime ≤ 10^9

# The schedules may be provided in any order.

def minimumLoadingDocks(schedules):
    arrivals = sorted(schedule[0] for schedule in schedules)
    departures = sorted(schedule[1] for schedule in schedules)

    arrival_pointer = 0
    departure_pointer = 0

    occupied_docks = 0
    maximum_docks = 0

    while arrival_pointer < len(schedules):
        if arrivals[arrival_pointer] < departures[departure_pointer]:
            occupied_docks += 1
            maximum_docks = max(maximum_docks, occupied_docks)
            arrival_pointer += 1
        else:
            occupied_docks -= 1
            departure_pointer += 1

    return maximum_docks




schedules = [[1, 4], [2, 5], [5, 8], [6, 9]]

# for _ in range(n):
#     arrival, departure = map(int, input().split())
#     schedules.append([arrival, departure])

print(minimumLoadingDocks(schedules))