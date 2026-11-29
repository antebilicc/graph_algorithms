from help import read_graph

def degree_sequence(graph):
    deg = []
    for v in graph:
        deg.append(len(graph[v]))
    return sorted(deg, reverse=True)

def main():
    graph = read_graph('a.txt')
    print(graph)
    print(degree_sequence(graph))

if __name__ == "__main__":
    main()

