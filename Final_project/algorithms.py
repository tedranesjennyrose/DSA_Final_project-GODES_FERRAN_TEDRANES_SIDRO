# A. Breadth-First Search (BFS)
from collections import deque


def bfs(graph, start, destination):

    queue = deque([start])
    visited = [start]
    parent = {start: None}

    while queue:

        current = queue.popleft()

        if current == destination:
            break

        for neighbor in graph[current]:

            if neighbor not in visited:

                visited.append(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    if destination not in parent:
        return None

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return path

# B. Depth-First Search (DFS)
def dfs(graph, start, destination):

    stack = [start]
    visited = [start]
    parent = {start: None}

    while stack:

        current = stack.pop()

        if current == destination:
            break

        for neighbor in reversed(graph[current]):

            if neighbor not in visited:

                visited.append(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    if destination not in parent:
        return None

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return path