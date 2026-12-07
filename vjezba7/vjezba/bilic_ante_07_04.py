import time


def read_graph(filename):
    graph = {}

    with open(filename, "r", encoding="utf-8") as file:
        n, m = map(int, file.readline().split())

        for vertex in range(1, n + 1):
            graph[vertex] = {}

        for line in file:
            parts = line.split()
            if not parts:
                continue
            u, v, weight = parts
            u = int(u)
            v = int(v)
            weight = float(weight)
            graph[u][v] = weight
            graph[v][u] = weight

    return graph


def find(parent, vertex):
    if parent[vertex] != vertex:
        parent[vertex] = find(parent, parent[vertex])
    return parent[vertex]


def kruskal(graph):
    edges = []
    seen = set()

    for u in graph:
        for v, weight in graph[u].items():
            key = (min(u, v), max(u, v))
            if key not in seen:
                edges.append((u, v, weight))
                seen.add(key)

    edges.sort(key=lambda edge: edge[2])
    parent = {vertex: vertex for vertex in graph}
    tree = []

    for u, v, weight in edges:
        root_u = find(parent, u)
        root_v = find(parent, v)

        if root_u != root_v:
            tree.append((u, v, weight))
            parent[root_u] = root_v

        if len(tree) == len(graph) - 1:
            break

    return tree


def test_kruskal(filename):
    graph = read_graph(filename)

    start = time.perf_counter()
    tree = kruskal(graph)
    end = time.perf_counter()

    total = sum(weight for u, v, weight in tree)
    print(filename, "- Kruskal")
    print("Ukupna tezina:", total)
    print("Vrijeme:", end - start, "sekundi")
    print()


def test_networkx(filename):
    try:
        import networkx as nx
    except ImportError:
        print("Instaliraj NetworkX naredbom: pip install networkx")
        return

    graph = read_graph(filename)
    G = nx.Graph()

    for u in graph:
        for v, weight in graph[u].items():
            G.add_edge(u, v, weight=weight)

    start = time.perf_counter()
    T = nx.minimum_spanning_tree(G)
    end = time.perf_counter()

    print(filename, "- NetworkX")
    print("Ukupna tezina:", T.size(weight="weight"))
    print("Vrijeme:", end - start, "sekundi")
    print()


def main():
    filenames = ["mst_small.txt", "mst_medium.txt", "mst_large.txt"]

    for filename in filenames:
        test_kruskal(filename)

    print("Usporedba s NetworkX:")
    for filename in filenames:
        test_networkx(filename)


if __name__ == "__main__":
    main()