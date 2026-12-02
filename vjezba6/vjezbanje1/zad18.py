def farthest_cities(graph):
    best = None

    for u in graph:
        for v in graph[u]:
            distance = graph[u][v]

            if best is None or distance > best[0]:
                best = (distance, u, v)

    return best