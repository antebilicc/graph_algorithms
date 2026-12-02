def read_multigraph(filename):
    graph = {}

    with open(filename) as f:
        n, m = map(int, f.readline().split())

        for u in range(1, n + 1):
            graph[u] = []

        for line in f:
            u, v = map(int, line.split())

            graph[u].append(v)
            graph[v].append(u)

    return graph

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

