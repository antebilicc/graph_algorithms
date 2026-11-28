import bilic_ante_05_01 as help

def dfs(graph, u, visited, order):
    visited.add(u)
    order.append(u)
    for v in sorted(graph[u]):
        if v not in visited:
            dfs(graph, v, visited, order)

def dfs_order(graph, start):
    visited = set()
    order = []
    dfs(graph, start, visited, order)
    return order


def dfs_stack(graph, start):
    visited = set()
    stack = [start]

    while stack:
        u = stack.pop()

        if u not in visited:
            visited.add(u)

            for v in sorted(graph[u], reverse=True):
                if v not in visited:
                    stack.append(v)

    return visited

def main():
    graf = help.read_graph("graf.txt")
    order = dfs_order(graf, 4)
    print(order)
    visited = dfs_stack(graf, 4)
    print(visited)

    graf2 = help.read_graph("lanac.txt")

    try:
        order2 = dfs_order(graf2, 1)
        print(order2)
    except RecursionError as e:
        print(e)

    visited2 = dfs_stack(graf2, 1)
    print(len(visited2))

if __name__ == "__main__":
    main()