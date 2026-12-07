import random


def quicksort(values):
	"""Return a sorted copy using randomized quicksort."""
	if len(values) <= 1:
		return values[:]

	pivot = random.choice(values)
	less = [value for value in values if value < pivot]
	equal = [value for value in values if value == pivot]
	greater = [value for value in values if value > pivot]

	return quicksort(less) + equal + quicksort(greater)


if __name__ == "__main__":
	numbers = [random.randint(0, 100) for _ in range(10)]
	print("Unsorted:", numbers)
	print("Sorted:  ", quicksort(numbers))
