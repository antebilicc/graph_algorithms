def odd_vertices(graph):
    odd = []

    for u in graph:
        if len(graph[u]) % 2 != 0:
            odd.append(u)

    return odd


def has_euler_tour(graph):
    return len(odd_vertices(graph)) == 0


def has_euler_trail(graph):
    return len(odd_vertices(graph)) in (0, 2)


