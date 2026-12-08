from collections import deque


def shortest_path(graph, start, target):
	"""Find a shortest path in an unweighted graph using BFS."""
	queue = deque([start])
	previous = {start: None}

	while queue:
		node = queue.popleft()
		if node == target:
			path = []
			while node is not None:
				path.append(node)
				node = previous[node]
			return path[::-1]

		for neighbor in graph.get(node, []):
			if neighbor not in previous:
				previous[neighbor] = node
				queue.append(neighbor)

	return None


graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["E"], "E": []}
print(shortest_path(graph, "A", "E"))
