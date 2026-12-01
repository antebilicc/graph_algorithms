import help
from collections import deque

def distance(graph, u, v):
    dist = {u: 0}
    q = deque([u])
    while q:
        x = q.popleft()
        for y in graph[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)

    print(dist)
    return dist[v] if v in dist else None

def main():
    a= help.read_graph("a.txt")

    print(distance(a, 1, 8))

if __name__ == "__main__":
    main()