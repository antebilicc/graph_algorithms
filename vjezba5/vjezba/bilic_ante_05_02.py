from collections import deque
import bilic_ante_05_01 as help

def bfs(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)

    return dist

def levels(dist):
    result = [[] for i in range(max(dist.values()) + 1)]
    
    for v in dist:
        d = dist[v]
        result[d].append(v)

    for level in result:
        level.sort()

    return result


def bfs_parent(graph, start):
    parent = {start: None}
    q = deque([start])

    while q:
        u = q.popleft()

        for v in sorted(graph[u]):
            if v not in parent:
                parent[v] = u
                q.append(v)

    return parent

def path(parent, t):
    result = []

    while t is not None:
        result.append(t)
        t = parent[t]

    result.reverse()
    return result


def eccentricity(graph, v):
    dist = bfs(graph, v)
    return max(dist.values())


def diameter(graph):
    ecc = []

    for v in graph:
        ecc.append(eccentricity(graph, v))

    return max(ecc)

def main():
    graf = help.read_graph("graf.txt")
    distances = bfs(graf, 4)
    print(distances)
    print(levels(distances))
    parent = bfs_parent(graf, 4)
    print(parent)
    print(path(parent, 12))

    print(eccentricity(graf, 4))
    print(diameter(graf))


if __name__ == "__main__":
    main()