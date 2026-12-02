from collections import deque


def read_digraph(filename):
    graph = {}

    with open(filename) as f:
        for line in f:
            u, v = line.split()

            if u not in graph:
                graph[u] = set()

            if v not in graph:
                graph[v] = set()

            graph[u].add(v)

    return graph


def in_degrees(graph):
    degrees = {}

    for u in graph:
        degrees[u] = 0

    for u in graph:
        for v in graph[u]:
            degrees[v] += 1

    return degrees


def sources(graph):
    degrees = in_degrees(graph)

    result = []

    for u in graph:
        if degrees[u] == 0:
            result.append(u)

    return sorted(result)


def sinks(graph):
    result = []

    for u in graph:
        if len(graph[u]) == 0:
            result.append(u)

    return sorted(result)


def is_topological(graph, order):
    if len(order) != len(graph) or set(order) != set(graph):
        return False

    position = {}

    for i, u in enumerate(order):
        position[u] = i

    for u in graph:
        for v in graph[u]:
            if position[u] > position[v]:
                return False

    return True


def topo_sort(graph):
    degrees = in_degrees(graph)

    q = deque(sources(graph))

    result = []

    while q:
        u = q.popleft()
        result.append(u)

        for v in sorted(graph[u]):
            degrees[v] -= 1

            if degrees[v] == 0:
                q.append(v)

    return result


def main():
    graph = read_digraph('predmeti.txt')

    print(graph)

    print(in_degrees(graph))

    print(sources(graph))

    print(sinks(graph))

    order = topo_sort(graph)
    print(order)

    print(is_topological(graph, order))

    graph_error = read_digraph('predmeti_greska.txt')
    order_error = topo_sort(graph_error)

    
    print(is_topological(graph_error, order_error))

    if len(order_error) < len(graph_error):
        print("Neki kolegiji nedostaju zbog ciklusa u grafu.")


if __name__ == "__main__":
    main()

