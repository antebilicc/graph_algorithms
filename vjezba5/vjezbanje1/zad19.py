import help

def cycle_dfs(graph, u, parent, visited):
    visited.add(u)
    for v in sorted(graph[u]):
        if v not in visited:
            if cycle_dfs(graph, v, u, visited):
                return True
        elif v != parent:
            return True
    return False

def has_cycle(graph):
    visited = set()
    for u in sorted(graph):
        if u not in visited:
            if cycle_dfs(graph, u, None, visited):
                return True
    return False


def main():
    graph = help.read_graph("a.txt")
    print(has_cycle(graph))

    graph2 = {
        1: {2},
        2: {1, 3},
        3: {2},
        4: set()
    }

    print(has_cycle(graph2))


if __name__ == "__main__":
    main()