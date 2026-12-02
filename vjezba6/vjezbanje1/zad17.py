def nearest_cities(graph):
    result = {}

    for city in graph:
        nearest = min(graph[city], key=graph[city].get)
        result[city] = nearest

    return result