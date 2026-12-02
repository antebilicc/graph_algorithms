import help

def edges_to_add(graph):
    odd = 0

    for u in graph:
        if len(graph[u]) % 2 != 0:
            odd += 1

    return odd // 2

def main():
    graph = help.read_multigraph("konigsberg.txt")
    print(edges_to_add(graph))

if __name__ == "__main__":
    main()