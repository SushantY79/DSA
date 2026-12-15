import heapq


def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        distance, node = heapq.heappop(queue)

        if distance != distances[node]:
            continue

        for neighbor, weight in graph[node].items():
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(queue, (candidate, neighbor))

    return distances


graph = {
    "A": {"B": 4, "C": 2},
    "B": {"D": 3},
    "C": {"B": 1, "D": 7},
    "D": {},
}

print(dijkstra(graph, "A"))
