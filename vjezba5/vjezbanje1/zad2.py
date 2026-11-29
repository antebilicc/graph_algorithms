from help import read_graph

def is_walk(graph, walk):
    if len(walk) == 0:
        return False
    for v in walk:
        if v not in graph:
            return False
    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]
        if v not in graph[u]:
            return False
    return True

def is_trail(graph, walk):
    if not is_walk(graph, walk):
        return False
    bridovi = set()
    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]
        if (u, v) in bridovi or (v, u) in bridovi:
            return False
        bridovi.add((u, v))
    return True

def main():
    graph = read_graph('a.txt')
    print(is_trail(graph, [4, 5, 6, 4, 3]))
    print(is_trail(graph, [1, 2, 3, 1, 2]))

if __name__ == '__main__':
    main()
