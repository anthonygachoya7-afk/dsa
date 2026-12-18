import heapq


def dijkstra(graph, source):
    """
    Computes shortest paths from 'source' using a binary min-heap priority queue.
    Requires non-negative edge weights.

    Time Complexity:  O((V + E) log V)
    Space Complexity: O(V + E)
    """
    dist = {v: float('inf') for v in graph}
    dist[source] = 0
    pq = [(0, source)]  # (current_distance, vertex)

    while pq:
        current_d, u = heapq.heappop(pq)
        if current_d > dist[u]:
            continue

        for v, weight in graph[u]:
            if weight < 0:
                raise ValueError("Dijkstra's algorithm does not support negative weights.")
            distance = current_d + weight
            if distance < dist[v]:
                dist[v] = distance
                heapq.heappush(pq, (distance, v))

    return dist


if __name__ == "__main__":
    sample_graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 5), ('D', 10)],
        'C': [('E', 3)],
        'D': [('F', 11)],
        'E': [('D', 4)],
        'F': []
    }
    print("Dijkstra Distances from A:", dijkstra(sample_graph, 'A'))