def is_hamilton_path(graph, path):
    if len(path) != len(graph):
        return False

    if set(path) != set(graph):
        return False

    for i in range(len(path) - 1):
        if path[i + 1] not in graph[path[i]]:
            return False

    return True

def main():
    graph = {
        1: {2, 4},
        2: {1, 3},
        3: {2, 5},
        4: {1, 5},
        5: {3, 4}
    }

    print(is_hamilton_path(graph, [1,2,3,4,5]))
    print(is_hamilton_path(graph, [1, 2, 4, 5]))

if __name__ == "__main__":
    main()