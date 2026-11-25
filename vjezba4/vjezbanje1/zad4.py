def read(filename):
    labels = []
    bridovi = []

    with open(filename, 'r') as f:
        lines = f.readlines()

    br = 0
    section = None

    for line in lines:
        parts = line.split()

        if not parts:
            continue

        if parts[0].startswith("*Vertices"):
            br = int(parts[1])
            section = "vertices"
            continue

        elif parts[0].startswith("*Edges"):
            section = "edges"
            continue

        if section == "vertices":
            labels.append(parts[1].strip('"'))

        elif section == "edges":
            i = int(parts[0]) - 1
            j = int(parts[1]) - 1
            bridovi.append((i, j))

    matrica = [[0] * len(bridovi) for _ in range(br)]
    
    for k, (i, j) in enumerate(bridovi):
        matrica[i][k] = 1
        matrica[j][k] = 1

    return labels, matrica

def fun2(matrica, labels):
    nova = [[0] * len(matrica) for _ in range(len(matrica))]

    for j in range(len(matrica[0])):
        vrhovi = []
        for i in range(len(matrica)):
            if matrica[i][j] == 1:
                vrhovi.append(i)
        if len(vrhovi) == 2:
            a, b = vrhovi
            nova[a][b] = 1
            nova[b][a] = 1

    return nova, labels

def main():
    labels, matrica = read("test.net")

    for row in matrica:
        print(row)
    print(labels)

    nova, labels = fun2(matrica, labels)

    for row in nova:
        print(row)
    print(labels)

if __name__ == "__main__":  
    main()