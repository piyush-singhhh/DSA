# ============================================================
#                         BFS REVISION
# ============================================================
#
# Topics covered:
#
# 1. Basic BFS using Adjacency List
# 2. BFS using Adjacency Matrix
# 3. BFS on Disconnected Graph
# 4. BFS Shortest Distance
# 5. BFS Shortest Path
# 6. BFS Level Order
# 7. Cycle Detection - Undirected Graph
# 8. Cycle Detection - Directed Graph (Kahn's Algorithm)
# 9. BFS on Grid / Matrix
# 10. BFS Shortest Path in Grid
# 11. Multi-Source BFS
# 12. Connected Components
#
# Time Complexity of normal BFS:
# O(V + E)
#
# Space Complexity:
# O(V)
#
# ============================================================


from collections import deque


# ============================================================
# 1. BASIC BFS - ADJACENCY LIST
# ============================================================

def bfs(graph, start):

    visited = set()
    q = deque()

    # Mark start node visited
    visited.add(start)

    # Put start node into queue
    q.append(start)

    while q:

        # Remove from front of queue
        node = q.popleft()

        print(node, end=" ")

        # Visit all neighbours
        for neighbour in graph[node]:

            if neighbour not in visited:

                # Mark visited when adding to queue
                visited.add(neighbour)

                q.append(neighbour)


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

print("Basic BFS:")
bfs(graph, 0)
print()


# ============================================================
# 2. BFS USING ADJACENCY MATRIX
# ============================================================

def bfs_matrix(matrix, start):

    n = len(matrix)

    visited = [False] * n

    q = deque()

    visited[start] = True
    q.append(start)

    while q:

        node = q.popleft()

        print(node, end=" ")

        # Check every possible vertex
        for neighbour in range(n):

            # Edge exists
            if matrix[node][neighbour] == 1:

                if not visited[neighbour]:

                    visited[neighbour] = True
                    q.append(neighbour)


matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]

print("BFS Matrix:")
bfs_matrix(matrix, 0)
print()


# ============================================================
# 3. BFS FOR DISCONNECTED GRAPH
# ============================================================
#
# Normal BFS only visits nodes reachable from start.
#
# For disconnected graph:
# Start BFS from every unvisited node.
# ============================================================

def bfs_disconnected(graph):

    visited = set()

    for start in graph:

        # New connected component
        if start not in visited:

            q = deque()

            visited.add(start)
            q.append(start)

            while q:

                node = q.popleft()

                print(node, end=" ")

                for neighbour in graph[node]:

                    if neighbour not in visited:

                        visited.add(neighbour)
                        q.append(neighbour)


graph2 = {
    0: [1],
    1: [0],
    2: [3],
    3: [2],
    4: []
}

print("Disconnected BFS:")
bfs_disconnected(graph2)
print()


# ============================================================
# 4. COUNT CONNECTED COMPONENTS USING BFS
# ============================================================

def count_components(graph):

    visited = set()
    count = 0

    for start in graph:

        if start not in visited:

            count += 1

            q = deque()

            visited.add(start)
            q.append(start)

            while q:

                node = q.popleft()

                for neighbour in graph[node]:

                    if neighbour not in visited:

                        visited.add(neighbour)
                        q.append(neighbour)

    return count


print("Connected Components:")
print(count_components(graph2))


# ============================================================
# 5. BFS SHORTEST DISTANCE
# ============================================================
#
# BFS gives shortest path in an UNWEIGHTED graph.
# ============================================================

def shortest_distance(graph, start, target):

    visited = set()

    q = deque()

    # Store (node, distance)
    q.append((start, 0))

    visited.add(start)

    while q:

        node, distance = q.popleft()

        # Target found
        if node == target:
            return distance

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)

                q.append(
                    (neighbour, distance + 1)
                )

    # Target cannot be reached
    return -1


graph3 = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1, 5],
    4: [2, 5],
    5: [3, 4]
}

print("Shortest Distance:")
print(shortest_distance(graph3, 0, 5))


# ============================================================
# 6. BFS DISTANCE FROM SOURCE TO EVERY NODE
# ============================================================

def bfs_distance(graph, start):

    # -1 means not visited
    distance = {
        node: -1
        for node in graph
    }

    q = deque()

    distance[start] = 0
    q.append(start)

    while q:

        node = q.popleft()

        for neighbour in graph[node]:

            if distance[neighbour] == -1:

                distance[neighbour] = (
                    distance[node] + 1
                )

                q.append(neighbour)

    return distance


print("Distance from source:")
print(bfs_distance(graph3, 0))


# ============================================================
# 7. BFS SHORTEST PATH
# ============================================================
#
# Distance tells us HOW FAR.
# Parent array tells us WHICH PATH.
# ============================================================

def bfs_path(graph, start, target):

    visited = set()

    parent = {}

    q = deque()

    visited.add(start)
    q.append(start)

    # Start has no parent
    parent[start] = None

    while q:

        node = q.popleft()

        if node == target:
            break

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)

                # Store parent
                parent[neighbour] = node

                q.append(neighbour)

    # Target not found
    if target not in visited:
        return []

    # Reconstruct path
    path = []

    current = target

    while current is not None:

        path.append(current)

        current = parent[current]

    # Reverse because we started from target
    path.reverse()

    return path


print("Shortest Path:")
print(bfs_path(graph3, 0, 5))


# ============================================================
# 8. BFS LEVEL ORDER
# ============================================================
#
# len(q) gives the number of nodes
# present in the current level.
# ============================================================

def bfs_levels(graph, start):

    visited = set()

    q = deque()

    visited.add(start)
    q.append(start)

    level = 0

    while q:

        # Number of nodes in current level
        size = len(q)

        print("Level", level, ":", end=" ")

        for _ in range(size):

            node = q.popleft()

            print(node, end=" ")

            for neighbour in graph[node]:

                if neighbour not in visited:

                    visited.add(neighbour)
                    q.append(neighbour)

        print()

        level += 1


print("BFS Levels:")
bfs_levels(graph3, 0)


# ============================================================
# 9. CYCLE DETECTION - UNDIRECTED GRAPH
# ============================================================
#
# IMPORTANT:
# For undirected graph we store:
#
# (node, parent)
#
# If neighbour is already visited AND
# neighbour != parent
#
# => Cycle exists
# ============================================================

def cycle_undirected(graph):

    visited = set()

    for start in graph:

        if start in visited:
            continue

        q = deque()

        # Store (node, parent)
        q.append((start, -1))

        visited.add(start)

        while q:

            node, parent = q.popleft()

            for neighbour in graph[node]:

                # Not visited
                if neighbour not in visited:

                    visited.add(neighbour)

                    # Current node becomes parent
                    q.append(
                        (neighbour, node)
                    )

                # Already visited
                elif neighbour != parent:

                    # Visited neighbour is not parent
                    # Therefore cycle exists
                    return True

    return False


cycle_graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}

print("Undirected Cycle:")
print(cycle_undirected(cycle_graph))


# ============================================================
# 10. CYCLE DETECTION - DIRECTED GRAPH
# ============================================================
#
# BFS approach:
# KAHN'S ALGORITHM
#
# 1. Calculate indegree
# 2. Put all indegree-0 nodes into queue
# 3. Process queue
# 4. Reduce indegree
# 5. If all nodes processed -> no cycle
# 6. Otherwise -> cycle exists
# ============================================================

def cycle_directed(graph, n):

    # Calculate indegree
    indegree = [0] * n

    for node in graph:

        for neighbour in graph[node]:

            indegree[neighbour] += 1

    q = deque()

    # Add all nodes having indegree 0
    for node in range(n):

        if indegree[node] == 0:

            q.append(node)

    count = 0

    while q:

        node = q.popleft()

        count += 1

        for neighbour in graph[node]:

            indegree[neighbour] -= 1

            # New indegree becomes 0
            if indegree[neighbour] == 0:

                q.append(neighbour)

    # If not all nodes processed
    # then cycle exists
    return count != n


directed_graph = {
    0: [1],
    1: [2],
    2: [0]
}

print("Directed Cycle:")
print(cycle_directed(directed_graph, 3))


# ============================================================
# 11. BFS ON GRID / MATRIX
# ============================================================
#
# Movement:
#
#       UP
#       (-1,0)
#
# LEFT  (r,c)  RIGHT
#
#       DOWN
#       (1,0)
#
# ============================================================

def bfs_grid(grid, start):

    rows = len(grid)
    cols = len(grid[0])

    q = deque()

    visited = set()

    q.append(start)
    visited.add(start)

    # 4 directions
    directions = [
        (-1, 0),   # UP
        (1, 0),    # DOWN
        (0, -1),   # LEFT
        (0, 1)     # RIGHT
    ]

    while q:

        r, c = q.popleft()

        print((r, c), end=" ")

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            # Check boundaries
            if 0 <= nr < rows and 0 <= nc < cols:

                if (nr, nc) not in visited:

                    visited.add((nr, nc))

                    q.append((nr, nc))


grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]

print("Grid BFS:")
bfs_grid(grid, (0, 0))
print()


# ============================================================
# 12. BFS SHORTEST PATH IN GRID
# ============================================================
#
# Here:
# 0 = open
# 1 = blocked
# ============================================================

def grid_shortest_path(grid, start, target):

    rows = len(grid)
    cols = len(grid[0])

    q = deque()

    visited = set()

    # (row, column, distance)
    q.append(
        (start[0], start[1], 0)
    )

    visited.add(start)

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while q:

        r, c, distance = q.popleft()

        # Target reached
        if (r, c) == target:

            return distance

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            # Boundary check
            if 0 <= nr < rows and 0 <= nc < cols:

                # Cell must be open
                if grid[nr][nc] == 0:

                    if (nr, nc) not in visited:

                        visited.add((nr, nc))

                        q.append(
                            (
                                nr,
                                nc,
                                distance + 1
                            )
                        )

    return -1


grid2 = [
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0]
]

print("Grid Shortest Distance:")
print(
    grid_shortest_path(
        grid2,
        (0, 0),
        (2, 2)
    )
)


# ============================================================
# 13. MULTI-SOURCE BFS
# ============================================================
#
# VERY IMPORTANT FOR LEETCODE
#
# Instead of putting ONE source into queue,
# put ALL sources initially.
#
# Example:
#
# 1 = source
# 0 = unvisited
#
# Find distance from nearest 1.
# ============================================================

def multi_source_bfs(grid):

    rows = len(grid)
    cols = len(grid[0])

    q = deque()

    distance = [
        [-1] * cols
        for _ in range(rows)
    ]

    # Add ALL sources
    for r in range(rows):

        for c in range(cols):

            if grid[r][c] == 1:

                q.append((r, c))

                distance[r][c] = 0

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while q:

        r, c = q.popleft()

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:

                # Not visited yet
                if distance[nr][nc] == -1:

                    distance[nr][nc] = (
                        distance[r][c] + 1
                    )

                    q.append((nr, nc))

    return distance


grid3 = [
    [0, 0, 1],
    [0, 0, 0],
    [1, 0, 0]
]

print("Multi-Source BFS:")
print(
    multi_source_bfs(grid3)
)


# ============================================================
# 14. 8-DIRECTION GRID BFS
# ============================================================
#
# Sometimes movement is allowed in:
# up, down, left, right
# AND diagonals.
# ============================================================

directions_8 = [

    (-1, 0),   # UP
    (1, 0),    # DOWN
    (0, -1),   # LEFT
    (0, 1),    # RIGHT

    (-1, -1),  # UP-LEFT
    (-1, 1),   # UP-RIGHT
    (1, -1),   # DOWN-LEFT
    (1, 1)     # DOWN-RIGHT
]


# ============================================================
# 15. TOPOLOGICAL SORT USING BFS
# ============================================================
#
# Kahn's Algorithm
#
# Works only for DIRECTED graph.
#
# If result contains fewer than n nodes:
# graph contains a cycle.
# ============================================================

def topological_sort(graph, n):

    indegree = [0] * n

    # Calculate indegree
    for node in graph:

        for neighbour in graph[node]:

            indegree[neighbour] += 1

    q = deque()

    # Start with indegree 0
    for node in range(n):

        if indegree[node] == 0:

            q.append(node)

    result = []

    while q:

        node = q.popleft()

        result.append(node)

        for neighbour in graph[node]:

            indegree[neighbour] -= 1

            if indegree[neighbour] == 0:

                q.append(neighbour)

    # Cycle exists
    if len(result) != n:

        return []

    return result


dag = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

print("Topological Sort:")
print(topological_sort(dag, 4))


# ============================================================
#                    IMPORTANT PATTERNS
# ============================================================


# ------------------------------------------------------------
# BASIC BFS
# ------------------------------------------------------------

"""
visited = set()
q = deque([start])
visited.add(start)

while q:

    node = q.popleft()

    for neighbour in graph[node]:

        if neighbour not in visited:

            visited.add(neighbour)
            q.append(neighbour)
"""


# ------------------------------------------------------------
# BFS + DISTANCE
# ------------------------------------------------------------

"""
q.append((start, 0))

while q:

    node, distance = q.popleft()

    for neighbour in graph[node]:

        if neighbour not in visited:

            visited.add(neighbour)

            q.append(
                (neighbour, distance + 1)
            )
"""


# ------------------------------------------------------------
# BFS + PARENT
# ------------------------------------------------------------

"""
parent = {start: None}

q.append(start)

while q:

    node = q.popleft()

    for neighbour in graph[node]:

        if neighbour not in parent:

            parent[neighbour] = node

            q.append(neighbour)
"""


# ------------------------------------------------------------
# UNDIRECTED CYCLE
# ------------------------------------------------------------

"""
q.append((start, -1))

while q:

    node, parent = q.popleft()

    for neighbour in graph[node]:

        if neighbour not in visited:

            visited.add(neighbour)

            q.append(
                (neighbour, node)
            )

        elif neighbour != parent:

            return True
"""


# ------------------------------------------------------------
# DIRECTED CYCLE
# ------------------------------------------------------------

"""
1. Calculate indegree

2. Add indegree-0 nodes to queue

3. Process queue

4. Decrease indegree

5. If indegree becomes 0:
       add to queue

6. count != number of vertices
       cycle exists
"""


# ------------------------------------------------------------
# GRID BFS
# ------------------------------------------------------------

"""
directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

q.append((r, c))

while q:

    r, c = q.popleft()

    for dr, dc in directions:

        nr = r + dr
        nc = c + dc

        if 0 <= nr < rows and \
           0 <= nc < cols:

            # process
            pass
"""


# ============================================================
#                    BFS CHEAT SHEET
# ============================================================

"""
BFS uses:

    QUEUE

Python:

    from collections import deque

    q = deque()

Add:

    q.append(x)

Remove:

    q.popleft()


MAIN USES:

1. Normal traversal
2. Shortest path in UNWEIGHTED graph
3. Connected components
4. Level order traversal
5. Undirected cycle detection
6. Grid problems
7. Multi-source BFS
8. Topological sort
9. Directed cycle detection using Kahn's algorithm


TIME:

    O(V + E)

SPACE:

    O(V)


IMPORTANT:

BFS + distance
    -> shortest path

BFS + parent
    -> reconstruct path

BFS + (node, parent)
    -> undirected cycle

BFS + indegree
    -> topological sort
    -> directed cycle

BFS + directions
    -> grid problems

BFS + multiple initial sources
    -> multi-source BFS
"""
