def dirac(graph):
    n = len(graph)

    if n < 3:
        return False

    for u in graph:
        if len(graph[u]) < n / 2:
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

    print(dirac(graph))

if __name__ == "__main__":
    main()