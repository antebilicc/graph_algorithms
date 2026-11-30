from collections import deque
import help

def bfs(graph, start):
    dist = {start:0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def is_connected(graph):
    start = min(graph)
    return len(bfs(graph, start)) == len(graph)


def je_ciklus_graf(graph):
    if len(graph) < 3:
        return False
    for v in graph:
        if len(graph[v]) != 2:
            return False
    return is_connected(graph)


def main():
    graph = help.read_graph('a.txt')
    print(graph)

    print(je_ciklus_graf(graph))

    graph2 = {1: {2,3}, 2: {1,3}, 3: {1,2}}
    print(je_ciklus_graf(graph2))


if __name__ == "__main__":
    main()