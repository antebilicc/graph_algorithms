def read_photos(filename):
    photos = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.split()
            if not parts:
                continue
            image, day, hour, minute = parts
            photos[image] = (int(day) * 24 + int(hour)) * 60 + int(minute)

    return photos


def photo_graph(photos):
    graph = {image: {} for image in photos}
    images = list(photos)

    for i in range(len(images)):
        for j in range(i + 1, len(images)):
            u = images[i]
            v = images[j]
            weight = abs(photos[u] - photos[v]) / 60
            graph[u][v] = weight
            graph[v][u] = weight

    return graph


def kruskal(graph):
    edges = []
    seen = set()

    for u in graph:
        for v, weight in graph[u].items():
            key = frozenset((u, v))
            if key not in seen:
                edges.append((u, v, weight))
                seen.add(key)

    edges.sort(key=lambda edge: edge[2])
    components = [{vertex} for vertex in graph]
    tree = []

    for u, v, weight in edges:
        set_u = None
        set_v = None

        for component in components:
            if u in component:
                set_u = component
            if v in component:
                set_v = component

        if set_u is not set_v:
            tree.append((u, v, weight))
            set_u.update(set_v)
            components.remove(set_v)

        if len(tree) == len(graph) - 1:
            break

    return tree


def albums(photos, tree, d):
    graph = {image: [] for image in photos}

    for u, v, weight in tree:
        if weight <= d:
            graph[u].append(v)
            graph[v].append(u)

    visited = set()
    result = []

    for image in graph:
        if image not in visited:
            album = []
            stack = [image]
            visited.add(image)

            while stack:
                current = stack.pop()
                album.append(current)

                for neighbor in graph[current]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            result.append(sorted(album))

    return result


def edges_to_remove(photos, tree, s):
    sorted_tree = sorted(tree, key=lambda edge: edge[2], reverse=True)

    for removed in range(len(sorted_tree) + 1):
        remaining_tree = sorted_tree[removed:]
        photo_albums = albums(photos, remaining_tree, float("inf"))

        if all(len(album) <= s for album in photo_albums):
            return removed

    return len(sorted_tree)


def print_degrees(tree):
    degrees = {}

    for u, v, weight in tree:
        degrees[u] = degrees.get(u, 0) + 1
        degrees[v] = degrees.get(v, 0) + 1

    for image in sorted(degrees):
        print(image, ":", degrees[image])


def main():
    photos = read_photos("fotografije.txt")
    graph = photo_graph(photos)
    tree = kruskal(graph)

    print("Broj vrhova:", len(graph))
    print("Broj bridova:", sum(len(adj) for adj in graph.values()) // 2)

    for d in (24, 12):
        photo_albums = albums(photos, tree, d)
        print(f"Broj albuma za d = {d}:", len(photo_albums))
        print("Velicine albuma:", sorted(len(album) for album in photo_albums))

    print("Broj bridova za ukloniti, s = 10:",
          edges_to_remove(photos, tree, 10))

    print("Stupnjevi vrhova:")
    print_degrees(tree)


if __name__ == "__main__":
    main()