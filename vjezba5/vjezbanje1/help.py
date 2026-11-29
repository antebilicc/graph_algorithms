def read_graph(filename):
    graph = {}
    with open(filename) as f:
        red = f.readline().split()
        n = int(red[0])
        m = int(red[1])
        for v in range(1, n + 1):
            graph[v] = set()
        for line in f:
            red = line.split()
            u = int(red[0])
            v = int(red[1])
            graph[u].add(v)
            graph[v].add(u)
    return graph
