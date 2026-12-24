import random


def randomized_quick_sort(values):
    if len(values) <= 1:
        return values

    pivot = random.choice(values)
    smaller = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    greater = [value for value in values if value > pivot]

    return (
        randomized_quick_sort(smaller)
        + equal
        + randomized_quick_sort(greater)
    )


if __name__ == "__main__":
    numbers = [random.randint(-50, 50) for _ in range(10)]
    print("Original:", numbers)
    print("Sorted:", randomized_quick_sort(numbers))
