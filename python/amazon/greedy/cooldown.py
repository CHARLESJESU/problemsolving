# Question 3: Order Processing With Cooldown

# An Amazon fulfillment server processes different types of customer orders. Each order type is represented by an uppercase English letter.

# The server can process exactly one order during each time unit. However, after processing an order of a particular type, it must wait at least cooldown time units before processing the same type again.

# During the waiting period, the server may:

# Process a different order type, or
# Remain idle if no valid order is available.

# Return the minimum number of time units required to process all orders.

# Function description

# Complete the function:

# def minimumProcessingTime(orders, cooldown):
# Parameters
# str orders[n]: the order types that must be processed
# int cooldown: the required gap between two identical order types
# Return value
# int: the minimum time required to process all orders

# Orders may be processed in any order.

# Example 1

# Input:

# orders = ["A", "A", "A", "B", "B", "B"]
# cooldown = 2

# Output:

# 8

# Explanation:

# One optimal processing arrangement is:

# A → B → idle → A → B → idle → A → B

# The timeline is:

# Time	Action
# 1	A
# 2	B
# 3	Idle
# 4	A
# 5	B
# 6	Idle
# 7	A
# 8	B

# Two time units occur between consecutive occurrences of the same order type.

# Therefore, the minimum processing time is 8.

# Example 2

# Input:

# orders = ["A", "A", "A", "B", "B", "B"]
# cooldown = 0

# Output:

# 6

# Explanation:

# Because the cooldown is 0, identical order types can be processed consecutively.

# One possible arrangement is:

# A → A → A → B → B → B

# All six orders require exactly six time units.

# Example 3

# Input:

# orders = ["A", "A", "A", "A", "B", "B", "C", "C"]
# cooldown = 2

# Output:

# 10

# Explanation:

# One optimal arrangement is:

# A → B → C → A → B → C → A → idle → idle → A

# All orders are processed while maintaining the required cooldown between identical order types.

def minimumProcessingTime(orders, cooldown):
    frequencies = {}

    for order in orders:
        frequencies[order] = frequencies.get(order, 0) + 1

    maximum_frequency = max(frequencies.values())

    maximum_frequency_count = 0

    for frequency in frequencies.values():
        if frequency == maximum_frequency:
            maximum_frequency_count += 1

    required_time = (
        (maximum_frequency - 1) * (cooldown + 1)
        + maximum_frequency_count
    )

    return max(len(orders), required_time)