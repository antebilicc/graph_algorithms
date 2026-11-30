import help
from collections import deque

def srediste(graph):
    s = min(graph.keys())
    dist = {s:0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    print(dist) 
    return (sorted([v for v in dist if dist[v] == max(dist.values()) // 2]), max(dist.values()) // 2)

def main():
    graf = help.read_graph("c.txt")
    print(graf)
    print(srediste(graf))

if __name__ == "__main__":
    main() 