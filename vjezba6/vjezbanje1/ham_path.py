def hamilton_path(graph):
    def backtrack(path):
        if len(path) == len(graph):
            return path

        u = path[-1]

        for v in graph[u]:
            if v not in path:
                result = backtrack(path + [v])

                if result is not None:
                    return result

        return None

    for start in graph:
        result = backtrack([start])

        if result is not None:
            return result

    return None