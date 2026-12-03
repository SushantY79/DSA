from collections import deque


def binary_search(values, target):
	"""Return the index of target in a sorted list, or -1 if absent."""
	left, right = 0, len(values) - 1
	while left <= right:
		mid = (left + right) // 2
		if values[mid] == target:
			return mid
		if values[mid] < target:
			left = mid + 1
		else:
			right = mid - 1
	return -1


def merge_sort(values):
	"""Return a sorted copy using merge sort."""
	if len(values) <= 1:
		return values[:]

	mid = len(values) // 2
	left = merge_sort(values[:mid])
	right = merge_sort(values[mid:])
	result = []
	i = j = 0

	while i < len(left) and j < len(right):
		if left[i] <= right[j]:
			result.append(left[i])
			i += 1
		else:
			result.append(right[j])
			j += 1

	return result + left[i:] + right[j:]


def bfs(graph, start):
	"""Return graph nodes in breadth-first order. Graph maps nodes to neighbors."""
	visited = {start}
	order = []
	queue = deque([start])

	while queue:
		node = queue.popleft()
		order.append(node)
		for neighbor in graph.get(node, []):
			if neighbor not in visited:
				visited.add(neighbor)
				queue.append(neighbor)

	return order
