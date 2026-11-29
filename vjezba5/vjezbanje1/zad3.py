from help import read_graph

def adjacency_matrix(graph):
    vrhovi = sorted(graph)
    A = []
    for u in vrhovi:
        red = []
        for v in vrhovi:
            if v in graph[u]:
                red.append(1)
            else:
                red.append(0)
        A.append(red)
    return A

def matrix_multiply(A, B):
    n = len(A)
    C = []
    for i in range(n):
        red = []
        for j in range(n):
            suma = 0
            for k in range(n):
                suma += A[i][k] * B[k][j]
            red.append(suma)
        C.append(red)
    return C

def fast_matrix_power(A, k):
    n = len(A)
    R = []
    for i in range(n):
        red = []
        for j in range(n):
            if i == j:
                red.append(1)
            else:
                red.append(0)
        R.append(red)
    while k > 0:
        if k % 2 == 1:
            R = matrix_multiply(R, A)
        A = matrix_multiply(A, A)
        k = k // 2
    return R

def count_walks(graph, u, v, k):
    A = adjacency_matrix(graph)
    B = fast_matrix_power(A, k)
    vrhovi = sorted(graph)
    return B[vrhovi.index(u)][vrhovi.index(v)]

def main():
    a = read_graph('a.txt')
    print(a)
    print(count_walks(a, 1, 1, 2)) 
    print(count_walks(a, 1, 7, 5))

if __name__ == "__main__":
    main() 