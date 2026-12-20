# Randomized QuickSort in Python
import random


def randomized_quick_sort(values):
    if len(values) <= 1:
        return values

    pivot = random.choice(values)
    lower = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    greater = [value for value in values if value > pivot]

    return (
        randomized_quick_sort(lower)
        + equal
        + randomized_quick_sort(greater)
    )


if __name__ == "__main__":
    numbers = [random.randint(-100, 100) for _ in range(10)]
    print("Before:", numbers)
    print("After:", randomized_quick_sort(numbers))
