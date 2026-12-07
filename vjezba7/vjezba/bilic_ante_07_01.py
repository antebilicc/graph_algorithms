
def read_graph(filename):
    graph = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.split()
            if not parts:
                continue
            u, v, weight = parts
            weight = float(weight)

            if u not in graph:
                graph[u] = {}
            if v not in graph:
                graph[v] = {}

            graph[u][v] = weight
            graph[v][u] = weight

    return graph


def kruskal(graph):
    edges = []
    seen = set()

    for u in graph:
        for v, weight in graph[u].items():
            key = frozenset((u, v))
            if key not in seen:
                edges.append((u, v, weight))
                seen.add(key)

    edges.sort(key=lambda edge: edge[2])

    components = [{vertex} for vertex in graph]
    tree = []

    for u, v, weight in edges:
        set_u = None
        set_v = None

        for component in components:
            if u in component:
                set_u = component
            if v in component:
                set_v = component

        if set_u is not set_v:
            tree.append((u, v, weight))
            set_u.update(set_v)
            components.remove(set_v)

        if len(tree) == len(graph) - 1:
            break

    return tree


def main():
    graph = read_graph("mjesta.txt")

    tree = kruskal(graph)

    total = sum(weight for u, v, weight in tree)

    for u, v, weight in tree:
        print(u, v, weight)

    print(total)


if __name__ == "__main__":
    main()
