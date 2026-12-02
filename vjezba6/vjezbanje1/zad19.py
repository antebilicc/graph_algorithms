def rotate_tour(tour, city):
    cities = tour[:-1]

    i = cities.index(city)

    rotated = cities[i:] + cities[:i]

    return rotated + [city]
