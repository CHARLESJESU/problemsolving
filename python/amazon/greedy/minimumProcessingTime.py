from collections import Counter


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

print(minimumProcessingTime(["A", "A", "A", "B", "B", "B"],2))