from heapq import heappush, heappop


def dijkstra(graph: dict[str, list[tuple[str, int]]], start: str) -> dict[str, int]:
    """Return the shortest distance from start to every reachable vertex."""
    distances = {start: 0}
    queue = [(0, start)]

    while queue:
        current_distance, vertex = heappop(queue)

        if current_distance != distances[vertex]:
            continue

        for neighbor, weight in graph.get(vertex, []):
            distance = current_distance + weight
            if distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = distance
                heappush(queue, (distance, neighbor))

    return distances


# Example
if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }

    print(dijkstra(graph, "A"))
