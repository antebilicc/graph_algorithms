import zad23

def neighbours_8(maze, cell):
    i, j = cell

    smjerovi = [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1)
    ]

    susjedi = []

    for di, dj in smjerovi:
        ni = i + di
        nj = j + dj

        if 0 <= ni < len(maze) and 0 <= nj < len(maze[ni]):
            if maze[ni][nj] != "#":
                susjedi.append((ni, nj))

    return susjedi

def main():
    maze = zad23.read_maze("mali_labirint.txt")
    print(neighbours_8(maze, (2, 3)))

if __name__ == "__main__":
    main()