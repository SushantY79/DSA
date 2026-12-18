import heapq
import random


def dijkstra(graph: dict[int, list[tuple[int, int]]], start: int) -> dict[int, int]:
    """Return the shortest distance from start to every reachable vertex."""
    distances = {start: 0}
    queue = [(0, start)]

    while queue:
        current_distance, vertex = heapq.heappop(queue)
        if current_distance != distances[vertex]:
            continue

        for neighbor, weight in graph.get(vertex, []):
            distance = current_distance + weight
            if distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))

    return distances


# Generate a random weighted graph.
node_count = 8
graph = {node: [] for node in range(node_count)}
for source in range(node_count):
    for target in range(node_count):
        if source != target and random.random() < 0.3:
            graph[source].append((target, random.randint(1, 10)))

print("Shortest distances:", dijkstra(graph, 0))
