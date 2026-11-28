def read_graph(filename):
    graph = {}

    with open(filename, 'r') as f:
        lines = f.readlines()

    parts = lines[0].split()
    n = int(parts[0])

    for i in range(1, n + 1):
        graph[i] = set()

    for line in lines[1:]:
        if line.strip() == "":
            continue

        parts = line.split()
        u = int(parts[0])
        v = int(parts[1])

        graph[u].add(v)
        graph[v].add(u)

    return graph

def is_walk(graph, walk):
    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]

        if v not in graph[u]:
            return False

    return True

def is_path(graph, walk):
    if not is_walk(graph, walk):
        return False
    if len(set(walk)) != len(walk):
        return False
    return True

def is_cycle(graph, walk):
    if not is_walk(graph, walk):
        return False
    if len(walk) < 3:
        return False
    if walk[0] != walk[-1]:
        return False
    if len(walk[:-1]) != len(set(walk[:-1])):
        return False
    return True

def main():
    graph = read_graph("graf.txt")
    print(graph)
    print(is_walk(graph, [4, 5, 8]))
    print(is_walk(graph, [4, 3, 4, 5]))
    print(is_walk(graph, [4, 5, 9, 8]))
    print(is_path(graph, [4, 3, 4, 5]))
    print(is_path(graph, [4, 5, 9, 8]))
    print(is_cycle(graph, [4, 3, 2, 7, 4]))

if __name__ == "__main__":
    main()