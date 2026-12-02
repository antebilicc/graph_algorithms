import help

def handshaking_lemma(graph, num_edges):
    degree_sum = 0

    for u in graph:
        degree_sum += len(graph[u])

    return degree_sum, num_edges, degree_sum == 2 * num_edges

def main():
    graph = help.read_multigraph("kucica.txt")

    num_edges = sum(len(neighbors) for neighbors in graph.values()) // 2

    degree_sum, num_edges, lemma_holds = handshaking_lemma(graph, num_edges)

    print(f"Sum of degrees: {degree_sum}")
    print(f"Number of edges: {num_edges}")
    print(f"Handshaking lemma holds: {lemma_holds}")

if __name__ == "__main__":
    main()