from itertools import permutations

# Calculates the total distance of a full route
def calculate_route_distance(route, distance_matrix):
    total_distance = 0

    # Add the distance between each city in the route
    for i in range(len(route) - 1):
        current_city = route[i]
        next_city = route[i + 1]
        total_distance += distance_matrix[current_city][next_city]

    # Return to the starting city
    total_distance += distance_matrix[route[-1]][route[0]]

    return total_distance


# Brute force TSP checks every possible route
def traveling_salesman(distance_matrix, start_city=0):
    cities = list(range(len(distance_matrix)))

    # Remove the starting city so every route begins from the same place
    remaining_cities = [city for city in cities if city != start_city]

    shortest_distance = float("inf")
    best_route = None

    # Try every possible ordering of the remaining cities
    for permutation in permutations(remaining_cities):
        route = [start_city] + list(permutation)
        current_distance = calculate_route_distance(route, distance_matrix)

        # Update best route if this route is shorter
        if current_distance < shortest_distance:
            shortest_distance = current_distance
            best_route = route

    # Add starting city to the end to show the full round trip
    best_route.append(start_city)

    return best_route, shortest_distance


def print_route(route):
    return " -> ".join(str(city) for city in route)


def main():
    # Example distance matrix
    # distance_matrix[i][j] represents the distance from city i to city j
    distance_matrix = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]

    print("=== Traveling Salesman Problem ===")
    print("Brute Force Solution\n")

    best_route, shortest_distance = traveling_salesman(distance_matrix)

    print("Best Route:", print_route(best_route))
    print("Shortest Distance:", shortest_distance)


if __name__ == "__main__":
    main()
