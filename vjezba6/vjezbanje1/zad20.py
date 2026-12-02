def print_tour(graph, tour):
    total = 0

    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]

        distance = graph[u][v]

        print(f"{u} -> {v}: {distance} km")

        total += distance

    print(f"Ukupno: {total} km")