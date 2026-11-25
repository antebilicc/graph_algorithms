def citaj(filename):
    labels = []
    br = 0
    with open(filename, "r") as file:
        lines = file.readlines()
        
    section = None
    matrica = []
    
    for line in lines: 
        parts = line.split()
        if parts[0].startswith("*Vertices"):
            section = "ver"
            br = int(parts[1])
            matrica = [[0] * br for _ in range(br)]
            continue
            
        elif parts[0].startswith("*Edges"):
            section = "edg"
            continue
            
        if section == "ver":
            labels.append(parts[1].strip('""'))
            
        elif section == "edg":
            u = int(parts[0])
            v = int(parts[1])
            matrica[u-1][v-1] = 1
            matrica[v-1][u-1] = 1
            
    return matrica, labels

def fun2(matrica, labeli):
    d = {str(i).strip('""'):[] for i in labeli}
    vrhovi = []

    for i in range(len(matrica)):
        for j in range(len(matrica[i])):
            if matrica[i][j] == 1:
                d[labeli[i]].append(labeli[j])
    
    max_bridova = max(len(v) for v in d.values())
        
    vrhovi = [k for k, v in d.items() if len(v) == max_bridova]
        
    return d, vrhovi
    

def main():
    matrica, labeli = citaj("test.net")
    
    for row in matrica:
        print(row)
    print(labeli)
    
    d, vrhovi = fun2(matrica, labeli)
    print(d)
    print(vrhovi)
    
if __name__ == "__main__":
    main()