import itertools

TOWNS = ['Nairobi', 'Thika', 'Nyeri', 'Nanyuki', 'Meru', 'Embu']

MATRIX = [
    [0,   45,  150, 195, 225, 130],  # Nairobi
    [45,  0,   105, 150, 180, 85],   # Thika
    [150, 105, 0,   60,  125, 85],   # Nyeri
    [195, 150, 60,  0,   80,  140],  # Nanyuki
    [225, 180, 125, 80,  0,   95],   # Meru
    [130, 85,  85,  140, 95,  0]     # Embu
]


def tsp_exact(matrix, towns):
    """Brute-Force Exact TSP Solver - Time: O(n!) | Space: O(n)"""
    n = len(towns)
    best_dist = float('inf')
    best_tour = None
    for perm in itertools.permutations(range(1, n)):
        tour = (0,) + perm + (0,)
        cost = sum(matrix[tour[i]][tour[i + 1]] for i in range(n))
        if cost < best_dist:
            best_dist = cost
            best_tour = tour
    return [towns[i] for i in best_tour], best_dist


def tsp_nearest_neighbour(matrix, towns):
    """Nearest Neighbour Heuristic - Time: O(n^2) | Space: O(n)"""
    n = len(towns)
    visited = [False] * n
    tour = [0]
    visited[0] = True
    total = 0
    for _ in range(n - 1):
        last = tour[-1]
        next_town = min(
            (j for j in range(n) if not visited[j]),
            key=lambda j: matrix[last][j]
        )
        total += matrix[last][next_town]
        visited[next_town] = True
        tour.append(next_town)
    total += matrix[tour[-1]][0]
    tour.append(0)
    return [towns[i] for i in tour], total


if __name__ == "__main__":
    opt_route, opt_dist = tsp_exact(MATRIX, TOWNS)
    nn_route, nn_dist = tsp_nearest_neighbour(MATRIX, TOWNS)

    print("Exact Optimal Route:  ", " -> ".join(opt_route))
    print(f"Exact Minimum Distance: {opt_dist} km")
    print("Heuristic Route (NN): ", " -> ".join(nn_route))
    print(f"Heuristic Distance:     {nn_dist} km")
    budget = 500
    print(f"Feasible within {budget} km budget? {'YES' if opt_dist <= budget else 'NO'}")