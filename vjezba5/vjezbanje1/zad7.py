import help
from collections import deque

def is_connected(graph):
    visited = set()
    start = min(graph.keys())
    q = deque([start])

    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                q.append(v)

    return len(visited) == len(graph)


def main():
    graf = help.read_graph("b.txt")
    print(is_connected(graf))

if __name__ == "__main__":
    main()