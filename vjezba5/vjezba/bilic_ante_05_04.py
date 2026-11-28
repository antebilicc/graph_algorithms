from collections import deque

def read_maze(filename):
    with open(filename, "r") as f:
        maze = [line.strip() for line in f]

    return maze

def find(maze, ch):
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == ch:
                return (i, j)

    return None

def neighbours(maze, cell):
    i, j = cell

    directions = [
        (-1, 0),  # gore
        (1, 0),   # dolje
        (0, -1),  # lijevo
        (0, 1)    # desno
    ]

    result = []

    for di, dj in directions:
        ni = i + di
        nj = j + dj

        if (0 <= ni < len(maze) and
            0 <= nj < len(maze[ni]) and
            maze[ni][nj] != "#"):

            result.append((ni, nj))

    return result

def shortest_path(maze):
    start = find(maze, "S")
    end = find(maze, "E")

    queue = deque([start])

    parent = {start: None}

    while queue:
        cell = queue.popleft()

        if cell == end:
            break

        for neighbour in neighbours(maze, cell):
            if neighbour not in parent:
                parent[neighbour] = cell
                queue.append(neighbour)

    if end not in parent:
        return []

    path = []
    cell = end

    while cell is not None:
        path.append(cell)
        cell = parent[cell]

    path.reverse()

    return path

def draw_path(maze, p):
    result = [list(row) for row in maze]

    for i, j in p:
        if result[i][j] != "S" and result[i][j] != "E":
            result[i][j] = "*"

    return ["".join(row) for row in result]


def main():
    m = read_maze("labirint.txt")
    print(m)

    start = find(m, "S")
    end = find(m, "E")

    print(start)
    print(end)

    print(neighbours(m, (1, 1)))

    path = shortest_path(m)
    print(path)

    result = draw_path(m, path)
    for row in result:
        print(row)

if __name__ == "__main__":
    main()