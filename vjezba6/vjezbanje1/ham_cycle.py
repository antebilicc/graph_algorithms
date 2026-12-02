def hamilton_cycle(graph):
    def backtrack(path):
        if len(path) == len(graph):
            if path[0] in graph[path[-1]]:
                return path + [path[0]]

            return None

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