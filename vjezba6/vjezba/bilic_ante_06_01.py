from collections import Counter

def read_multigraph(filename):
    graph = {}

    with open(filename) as f:
        n, m = map(int, f.readline().split())

        for u in range(1, n + 1):
            graph[u] = []

        for line in f:
            u, v = map(int, line.split())

            graph[u].append(v)
            graph[v].append(u)

    return graph


def odd_vertices(graph):
    odd = []

    for u in graph:
        if len(graph[u]) % 2 != 0:
            odd.append(u)

    return odd


def has_euler_tour(graph):
    return len(odd_vertices(graph)) == 0


def has_euler_trail(graph):
    return len(odd_vertices(graph)) in (0, 2)


def is_euler_trail(graph, walk):
    graph_edges = Counter()
    walk_edges = Counter()
    

    for u in graph:
        for v in graph[u]:
            edge = (min(u, v), max(u, v))
            graph_edges[edge] += 1

    for edge in graph_edges:
        graph_edges[edge] //= 2

    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]

        edge = (min(u, v), max(u, v))
        walk_edges[edge] += 1
    print(walk_edges)

    return graph_edges == walk_edges

def hierholzer(graph, start):
    g = {u: list(graph[u]) for u in graph}

    stack = [start]
    circuit = []

    while stack:
        u = stack[-1]

        if g[u]:
            v = g[u].pop()
            g[v].remove(u)
            stack.append(v)
        else:
            circuit.append(stack.pop())

    return circuit[::-1]


def main():
    graph = read_multigraph("kucica.txt")

    print("Graf:", graph)
    print("Neparni vrhovi:", odd_vertices(graph))
    print("Eulerova tura:", has_euler_tour(graph))
    print("Eulerova staza:", has_euler_trail(graph))

    if has_euler_trail(graph):
        odd = odd_vertices(graph)

        if len(odd) == 2:
            start = odd[0]
        else:
            start = next((u for u in graph if graph[u]), None)

        if start is not None:
            walk = hierholzer(graph, start)

            print("Staza/tura:", walk)
            print("Provjera:", is_euler_trail(graph, walk))


if __name__ == "__main__":
    main()

