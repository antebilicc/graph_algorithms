import help
from collections import deque

def at_distance(graph, s, k):
    dist = {s:0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
        
    return [v for v in dist if dist[v] == k]

def main():
    graf = help.read_graph("a.txt")
    print(graf)
    print(at_distance(graf, 7, 3))

if __name__ == "__main__":
    main() 