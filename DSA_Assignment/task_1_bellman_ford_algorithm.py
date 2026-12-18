def bellman_ford(vertices, edges, source):
    """
    Computes shortest paths from 'source' using Bellman-Ford.
    Handles positive and negative edge weights and detects
    reachable negative-weight cycles.

    Time Complexity:  O(V * E)
    Space Complexity: O(V)
    """
    dist = {v: float('inf') for v in vertices}
    parent = {v: None for v in vertices}
    dist[source] = 0

    # Relax all edges |V| - 1 times
    for _ in range(len(vertices) - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                updated = True
        if not updated:
            break

    # V-th pass to detect reachable negative-weight cycles
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None, None, True

    return dist, parent, False


if __name__ == "__main__":
    # Test Case 1: Positive and negative edge weights (no negative cycle)
    V = ['A', 'B', 'C', 'D', 'E']
    E = [
        ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', -3),
        ('B', 'D', 2), ('C', 'E', 4), ('D', 'E', -1)
    ]
    dist, parent, neg_cycle = bellman_ford(V, E, 'A')
    print("Test 1 Distances:", dist)
    print("Test 1 Negative Cycle:", neg_cycle)

    # Test Case 2: Reachable negative-weight cycle (B -> C -> D -> B sums to -1)
    E_cycle = [('A', 'B', 1), ('B', 'C', 2), ('C', 'D', -4), ('D', 'B', 1)]
    _, _, neg_cycle_2 = bellman_ford(['A', 'B', 'C', 'D'], E_cycle, 'A')
    print("Test 2 Negative Cycle Detected:", neg_cycle_2)