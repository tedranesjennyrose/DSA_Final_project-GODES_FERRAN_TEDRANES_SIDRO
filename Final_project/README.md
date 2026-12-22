# Municipality Route Finder
## Gamay, Northern Samar

### Project Description

The Municipality Route Finder is a Python console application
that represents selected locations in Gamay, Northern Samar,
as a graph.

It allows users to select a starting location and destination
and find a route using two graph traversal algorithms:
Breadth-First Search (BFS) and Depth-First Search (DFS).

### Project Objectives

1. Represent selected locations as graph nodes.
2. Represent connections as graph edges.
3. Implement BFS and DFS algorithms.
4. Allow users to select starting and destination locations.
5. Display the route or an appropriate error message.


### Graph Representation

The project uses an Adjacency List.

Each location represents a node, while each connection
represents an edge.

The graph is unweighted and undirected. Connections are
illustrative assumptions for this academic project and
are not verified turn-by-turn road directions.

The graph contains 17 nodes.

### Algorithms Used

1. Breadth-First Search (BFS)

BFS explores neighboring nodes level by level.
It finds a route with the fewest edges in an
unweighted graph.

2. Depth-First Search (DFS)

DFS explores one path as far as possible before
backtracking. It finds a valid route if one exists,
but does not guarantee the shortest route.

### How to Run the Program

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:


python main.py

### Sample Test Cases

Test 1: BFS
Starting Point: Gamay Municipal Hall
Destination: Gamay Public Market
Expected Result: A valid route is displayed.

Test 2: DFS
Starting Point: Gamay Municipal Hall
Destination: Gamay Public Market
Expected Result: A valid route is displayed.

Test 3: No Available Route
Starting Point: Gamay Municipal Hall
Destination: Araw Beach (San Antonio)
Expected Result: No route exists between the
selected locations.

Test 4: Unknown Location
Starting Point: Unknown Place
Expected Result: Error: Unknown location entered.

### Limitations

This application uses a simplified graph for academic
demonstration. It does not calculate actual road distances,
travel times, or GPS navigation.