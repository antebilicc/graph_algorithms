from collections import deque
import help

def je_ciklus(graph):
    for v in graph:
        if len(graph[v]) != 2:
            return False

    start = next(iter(graph))
    posjeceni = {start}
    red = deque([start])

    while red:
        u = red.popleft()

        for v in graph[u]:
            if v not in posjeceni:
                posjeceni.add(v)
                red.append(v)

    return len(posjeceni) == len(graph)


def main():
    graph = help.read_graph('a.txt')
    print(graph)

    print(je_ciklus(graph))


if __name__ == "__main__":
    main()