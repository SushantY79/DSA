import random


def quicksort(values):
    """Sort a list in-place using randomized quicksort."""
    def partition(low, high):
        pivot_index = random.randint(low, high)
        values[pivot_index], values[high] = values[high], values[pivot_index]
        pivot = values[high]

        i = low
        for j in range(low, high):
            if values[j] <= pivot:
                values[i], values[j] = values[j], values[i]
                i += 1

        values[i], values[high] = values[high], values[i]
        return i

    def sort(low, high):
        if low < high:
            pivot = partition(low, high)
            sort(low, pivot - 1)
            sort(pivot + 1, high)

    sort(0, len(values) - 1)
    return values


if __name__ == "__main__":
    numbers = [random.randint(-100, 100) for _ in range(10)]
    print("Original:", numbers)
    print("Sorted:", quicksort(numbers))
