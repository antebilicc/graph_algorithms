def has_min_degree_2(graph):
    for u in graph:
        if len(graph[u]) < 2:
            return False

    return True

def main():
    graph = {1: {2, 3}, 2: {1, 3}, 3: {1, 2}}

    print(has_min_degree_2(graph))

if __name__ == "__main__":
    main()