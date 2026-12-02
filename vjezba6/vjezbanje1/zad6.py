def read_directed_multigraph(filename):
    graph = {}

    with open(filename) as f:
        next(f)
        for line in f:
            u, v = map(int, line.split())

            if u not in graph:
                graph[u] = []

            if v not in graph:
                graph[v] = []

            graph[u].append(v)

    return graph

def has_euler_tour_directed(graph):
    indegree = {u: 0 for u in graph}

    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    for u in graph:
        if indegree[u] != len(graph[u]):
            return False

    return True

def main():
    graph = read_directed_multigraph("usmjereni.txt")
    print(graph)
    print(has_euler_tour_directed(graph))

    graf2 = {1:[2], 2:[3], 3:[1,2]}
    print(has_euler_tour_directed(graf2))



if __name__ == "__main__":
    main()