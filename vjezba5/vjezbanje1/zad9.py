import help
from collections import deque

def farthest(graph, s):
    dist = {s:0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)

    print(dist)
    print(max(dist.values()))
    return ([v for v in dist if dist[v] == max(dist.values())], max(dist.values()))

def main():
    graf = help.read_graph("a.txt")
    print(graf)
    print(farthest(graf, 2))

if __name__ == "__main__":
    main() 