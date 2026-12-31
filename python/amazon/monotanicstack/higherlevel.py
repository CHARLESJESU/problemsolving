# Question 4: Next Higher Server Load

# Amazon monitors the load on one of its servers every minute. For each minute, the operations team wants to know how many minutes it must wait until the server records a strictly higher load.

# Given an integer array serverLoads, return an array waitTimes where:

# waitTimes[i]

# is the number of minutes after minute i until a strictly higher server load occurs.

# If there is no higher load after minute i, set waitTimes[i] to 0.

# A load equal to the current load is not considered higher.

# Function description

# Complete the function:

# def nextHigherServerLoad(serverLoads):
# Parameters
# int serverLoads[n]: server-load measurements recorded each minute
# Return value
# int[n]: the waiting time until a strictly higher load for every minute
# Example 1

# Input:

# serverLoads = [30, 40, 35, 50]

# Output:

# [1, 2, 1, 0]

# Explanation:

# At index 0, load 30 waits 1 minute for load 40.
# At index 1, load 40 waits 2 minutes for load 50.
# At index 2, load 35 waits 1 minute for load 50.
# At index 3, no later load is higher than 50, so the answer is 0.
# Example 2

# Input:

# serverLoads = [70, 60, 50, 40]

# Output:

# [0, 0, 0, 0]

# Explanation:

# The server load decreases continuously. No measurement has a strictly higher load later, so every waiting time is 0.

# Example 3

# Input:

# serverLoads = [20, 20, 25, 20, 30]

# Output:

# [2, 1, 2, 1, 0]

# Explanation:

# At index 0, load 20 waits 2 minutes for load 25.
# At index 1, load 20 waits 1 minute for load 25.
# At index 2, load 25 waits 2 minutes for load 30.
# At index 3, load 20 waits 1 minute for load 30.
# At index 4, there is no later measurement, so the answer is 0.

# Notice that the two consecutive values 20 and 20 are equal. An equal load does not satisfy the strictly-higher requirement.

# Example 4

# Input:

# serverLoads = [45, 50, 55, 60]

# Output:

# [1, 1, 1, 0]

# Explanation:

# Each load except the final one is followed immediately by a higher load. Therefore, the waiting time is 1 for the first three measurements and 0 for the last one.

# Example input
# 5
# 20 20 25 20 30
# Example output
# 2 1 2 1 0
# Input format
# The first line contains an integer n, the number of measurements.
# The second line contains n space-separated integers representing serverLoads.
# Output format

# Print n space-separated integers representing the waiting time for every measurement.

# Constraints
# 1 ≤ n ≤ 100000
# 0 ≤ serverLoads[i] ≤ 100000

# Your solution should be efficient enough to process 100000 measurements.

# def nextHigherServerLoad(serverLoads):
#     # Write your code here
#     result=[0]*len(serverLoads)
#     for i in range(len(serverLoads)-1):
#         j=i+1
#         while(j<len(serverLoads) and serverLoads[i]>=serverLoads[j]):
#             j+=1
#         if j==len(serverLoads):
#             j=i
#         result[i]=j-i
#     return result
def nextHigherServerLoad(serverLoads):
    # Write your code here
    nextgre={}
    temp=[]
    result=[0]*len(serverLoads)
    for i in range(len(serverLoads)):
        while(temp and serverLoads[temp[-1]]<serverLoads[i]):
            curr=temp.pop()
            result[curr]=i-curr
            print(result)
        temp.append(i)
    return result


serverLoads = [30,40,35,50]

result = nextHigherServerLoad(serverLoads)
print(result)

