
from itertools import permutations


def read_weighted(filename):
    graph = {}

    with open(filename, encoding="utf-8") as f:
        for line in f:
            u, v, weight = line.split()
            weight = int(weight)

            if u not in graph:
                graph[u] = {}

            if v not in graph:
                graph[v] = {}

            graph[u][v] = weight
            graph[v][u] = weight

    return graph


def is_hamilton_cycle(graph, tour):
    if tour[0] != tour[-1]:
        return False

    if len(tour) != len(graph) + 1:
        return False

    if set(tour[:-1]) != set(graph):
        return False

    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]

        if v not in graph[u]:
            return False

    return True


def tour_length(graph, tour):
    total = 0

    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]

        total += graph[u][v]

    return total


def brute_force(graph):
    cities = list(graph)
    start = cities[0]

    best_tour = None
    best_length = float("inf")

    for p in permutations(cities[1:]):
        tour = [start] + list(p) + [start]
        length = tour_length(graph, tour)

        if length < best_length:
            best_length = length
            best_tour = tour

    return best_tour


def nearest_neighbour(graph, start):
    visited = {start}
    tour = [start]
    current = start

    while len(visited) < len(graph):
        next_city = min(
            (city for city in graph[current] if city not in visited),
            key=lambda city: graph[current][city]
        )

        tour.append(next_city)
        visited.add(next_city)
        current = next_city

    tour.append(start)

    return tour


def main():
    graph = read_weighted("gradovi.txt")

    best_tour = brute_force(graph)

    print("Najbolja brute force tura:")
    print(best_tour)
    print("Duljina:", tour_length(graph, best_tour))

    print("\nNearest neighbour:")

    for city in graph:
        tour = nearest_neighbour(graph, city)

        print(city, tour_length(graph, tour))


if __name__ == "__main__":
    main()
