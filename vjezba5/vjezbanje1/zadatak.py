from collections import deque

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


def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)
    print(start)

    for v in graph[start]:
        if v not in visited:
            dfs(graph, v, visited)

    return visited

def main():
    graph = {
        1: {2, 3, 4},
        2: {1, 5, 6},
        3: {1, 7},
        4: {1, 8},
        5: {2},
        6: {2, 7},
        7: {3, 6, 8},
        8: {4, 7}
    }
    dist = bfs(graph, 4)

    for d in sorted(set(dist.values())):
        vrhovi = [v for v in dist if dist[v] == d]
        print(f"{d}: {', '.join(map(str, sorted(vrhovi)))}")

    dfs(graph, 4)

if __name__ == "__main__":
    main()