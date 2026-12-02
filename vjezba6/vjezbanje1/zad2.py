from collections import Counter

def is_euler_trail(graph, walk):
    graph_edges = Counter()
    walk_edges = Counter()
    

    for u in graph:
        for v in graph[u]:
            edge = (min(u, v), max(u, v))
            graph_edges[edge] += 1

    for edge in graph_edges:
        graph_edges[edge] //= 2

    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]

        edge = (min(u, v), max(u, v))
        walk_edges[edge] += 1
    print(walk_edges)

    return graph_edges == walk_edges

def is_euler_tour(graph, walk):
    if walk[0] != walk[-1]:
        return False

    return is_euler_trail(graph, walk)