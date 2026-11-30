import help

def dfs_path(graph, u, v, visited=None):
    if visited is None:
        visited = set()

    if u == v:
        return [u]

    visited.add(u)

    for susjed in graph[u]:
        if susjed not in visited:
            put = dfs_path(graph, susjed, v, visited)

            if put is not None:
                return [u] + put

    return None


def main():
    graph = help.read_graph("a.txt")
    print(dfs_path(graph, 4, 1))


if __name__ == "__main__":
    main()