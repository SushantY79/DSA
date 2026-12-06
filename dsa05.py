from collections import deque

def shortest_path(graph, start, target):
	"""Find a shortest path in an unweighted graph using BFS."""
	queue = deque([start])
	parent = {start: None}

	while queue:
		node = queue.popleft()
		if node == target:
			path = []
			while node is not None:
				path.append(node)
				node = parent[node]
			return path[::-1]

		for neighbor in graph.get(node, []):
			if neighbor not in parent:
				parent[neighbor] = node
				queue.append(neighbor)

	return None

graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}
print(shortest_path(graph, "A", "D"))
