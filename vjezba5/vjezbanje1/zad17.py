import help

def has_path(graph, u, v, visited = None):
    if u == v:
        return True
    if visited is None:
        visited = set()
    visited.add(u)
    for susjed in graph[u]:
        if susjed not in visited:
            if has_path(graph, susjed, v, visited):
                return True
    return False

def main():
    graf = help.read_graph("b.txt")
    print(graf)
    print(has_path(graf, 2, 7))

if __name__ == "__main__":
    main()