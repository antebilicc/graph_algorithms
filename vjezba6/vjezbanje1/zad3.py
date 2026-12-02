def hierholzer(graph, start):
    g = {u: list(graph[u]) for u in graph}

    stack = [start]
    circuit = []

    while stack:
        u = stack[-1]

        if g[u]:
            v = g[u].pop()
            g[v].remove(u)
            stack.append(v)
        else:
            circuit.append(stack.pop())

    return circuit[::-1]