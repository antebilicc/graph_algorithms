from itertools import permutations
import help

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
    first = cities[0]

    best = None
    best_len = None

    for p in permutations(cities[1:]):
        tour = [first] + list(p) + [first]

        length = tour_length(graph, tour)

        if best is None or length < best_len:
            best = tour
            best_len = length

    return best

def main():
    graph = help.read_weighted("graph.txt")
    best_tour = brute_force(graph)

    

if __name__ == "__main__":
    main()