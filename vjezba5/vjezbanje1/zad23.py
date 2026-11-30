def read_maze(filename):
    with open(filename, "r") as f:
        maze = [line.strip() for line in f]

    return maze

def count_free(maze):
    return sum(red.count(".") for red in maze)

def main():
    maze = read_maze("mali_labirint.txt")
    print(count_free(maze))

if __name__ == "__main__":
    main()