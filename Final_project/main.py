from graph import graph
from algorithms import bfs, dfs


def display_locations():

    print("\nAVAILABLE LOCATIONS")
    print("----------------------------")

    for location in graph:
        print("-", location)


def find_location(user_input):

    for location in graph:

        if location.lower() == user_input.lower():
            return location

    return None


def main():

    print("====================================")
    print("     MUNICIPALITY ROUTE FINDER")
    print("       GAMAY, NORTHERN SAMAR")
    print("====================================")

    display_locations()

    start_input = input("\nEnter starting location: ")
    destination_input = input("Enter destination: ")

    start = find_location(start_input)
    destination = find_location(destination_input)

    if start is None or destination is None:

        print("\nError: Unknown location entered.")
        return

    print("\nCHOOSE AN ALGORITHM")
    print("1. Breadth-First Search (BFS)")
    print("2. Depth-First Search (DFS)")

    choice = input("\nEnter your choice (1 or 2): ")

    if choice == "1":

        print("\nUsing BFS...")
        route = bfs(graph, start, destination)

    elif choice == "2":

        print("\nUsing DFS...")
        route = dfs(graph, start, destination)

    else:

        print("\nInvalid algorithm choice.")
        return

    if route is None:

        print("\nNo route exists between the selected locations.")

    else:

        print("\nROUTE FOUND")
        print("----------------------------")
        print(" -> ".join(route))
        print("\nTotal edges:", len(route) - 1)


if __name__ == "main":
    main()