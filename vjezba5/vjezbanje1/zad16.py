import help

def reachable(graph, u, visited = None): #broj vrhova do kojih se može doći iz zadanog vrha
    if visited is None:
        visited = set()
    visited.add(u)
    for v in graph[u]:
        if v not in visited:
            reachable(graph, v, visited)
    return len(visited)

def main():
    graf = help.read_graph("b.txt")
    print(reachable(graf, 6))

if __name__ == "__main__":
    main()

    