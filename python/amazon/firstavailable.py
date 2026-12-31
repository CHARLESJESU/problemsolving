# Problem 1: Amazon Locker — First Available Compartment
# Problem statement

# At an Amazon delivery hub, packages are temporarily assigned to storage compartments.

# Each compartment is represented by an integer:

# 0 means the compartment is available.
# 1 means the compartment is occupied.

# A delivery employee needs to find the first available compartment. Given the compartment status array, return the index of the first available compartment.

# If every compartment is occupied, return -1.

# Assume that compartment indexing starts from 0.

# Function description

# Complete the function:

# def findFirstAvailable(compartments):
# Parameters
# compartments: A list of integers containing only 0 and 1.
# Return value

# Return:

# The index of the first 0 in compartments.
# -1 if no compartment is available.
# Example 1
# Example input
# 5
# 1 1 0 1 0
# Example output
# 2
# Output explanation

# The compartment statuses are:

# Index	Status
# 0	Occupied
# 1	Occupied
# 2	Available
# 3	Occupied
# 4	Available

# Compartments at indices 2 and 4 are available. The first available compartment is at index 2, so the output is 2.

# Example 2
# Example input
# 4
# 1 1 1 1
# Example output
# -1
# Output explanation

# All four compartments are occupied. Since there is no available compartment, the function returns -1.

# Example 3
# Example input
# 6
# 0 1 1 0 0 1
# Example output
# 0
# Output explanation

# The compartment at index 0 is already available. Since it is the first compartment in the array, the output is 0.

def findFirstAvailable(compartments):
    # Write your code here
    for i in range(len(compartments)):
        if compartments[i]==0:
            return i
    return -1


n = int(input())
compartments = list(map(int, input().split()))

result = findFirstAvailable(compartments)
print(result)