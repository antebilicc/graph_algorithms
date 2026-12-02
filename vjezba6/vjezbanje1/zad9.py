import help

def ore(graph):
    n = len(graph)

    for u in graph:
        for v in graph:
            if u != v and v not in graph[u]:
                if len(graph[u]) + len(graph[v]) < n:
                    return False

    return n >= 3

def main():
    graph = {1: {3, 4, 5}, 2: {3, 4, 5}, 3: {1, 2}, 4: {1, 2}, 5: {1, 2}}

    print(ore(graph))

    graph2 = help.read_multigraph("kucica.txt")
    print(ore(graph2))

    graph3 = help.read_multigraph("leptir.txt")
    print(ore(graph3))

    graph4 = help.read_multigraph("petersen.txt")
    print(ore(graph4))

if __name__ == "__main__":
    main()