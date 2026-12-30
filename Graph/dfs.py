# ============================================================
#                         DFS REVISION
# ============================================================
#
# Topics covered:
#
# 1. Basic DFS - Recursive
# 2. Basic DFS - Iterative
# 3. DFS using Adjacency List
# 4. DFS using Adjacency Matrix
# 5. DFS on Disconnected Graph
# 6. Count Connected Components
# 7. DFS Shortest/Any Path
# 8. Path Reconstruction
# 9. Cycle Detection - Undirected Graph
# 10. Cycle Detection - Directed Graph
# 11. DFS on Grid / Matrix
# 12. Number of Islands
# 13. Flood Fill
# 14. Topological Sort using DFS
# 15. Detect Cycle + Topological Sort
# 16. Bipartite Graph using DFS
# 17. DFS Tree / Entry-Exit Time
#
# Time Complexity:
# O(V + E)
#
# Space Complexity:
# O(V)
#
# ============================================================


# ============================================================
# 1. BASIC DFS - RECURSIVE
# ============================================================
#
# DFS = Depth First Search
#
# Go as deep as possible before coming back.
#
# DFS uses:
#
#     Recursion -> implicit stack
#
# ============================================================

def dfs(graph, node, visited):

    # Mark current node visited
    visited.add(node)

    # Process current node
    print(node, end=" ")

    # Visit all neighbours
    for neighbour in graph[node]:

        if neighbour not in visited:

            dfs(graph, neighbour, visited)


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

print("Basic DFS:")

visited = set()

dfs(graph, 0, visited)

print()


# ============================================================
# 2. DFS - ITERATIVE
# ============================================================
#
# Instead of recursion:
#
#     use stack
#
# BFS -> Queue
# DFS -> Stack
#
# ============================================================

def dfs_iterative(graph, start):

    visited = set()

    stack = []

    # Add start node
    stack.append(start)

    while stack:

        # Remove from top
        node = stack.pop()

        # Skip if already visited
        if node in visited:
            continue

        # Mark visited
        visited.add(node)

        # Process node
        print(node, end=" ")

        # Add neighbours to stack
        for neighbour in graph[node]:

            if neighbour not in visited:

                stack.append(neighbour)


print("Iterative DFS:")

dfs_iterative(graph, 0)

print()


# ============================================================
# 3. DFS USING ADJACENCY MATRIX
# ============================================================

def dfs_matrix(matrix, node, visited):

    # Mark node visited
    visited[node] = True

    print(node, end=" ")

    n = len(matrix)

    # Check every possible neighbour
    for neighbour in range(n):

        # Edge exists
        if matrix[node][neighbour] == 1:

            if not visited[neighbour]:

                dfs_matrix(
                    matrix,
                    neighbour,
                    visited
                )


matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]

print("DFS Matrix:")

visited = [False] * len(matrix)

dfs_matrix(matrix, 0, visited)

print()


# ============================================================
# 4. DFS ON DISCONNECTED GRAPH
# ============================================================
#
# A single DFS cannot visit disconnected components.
#
# Therefore:
#
# for every node:
#     if not visited:
#         DFS(node)
#
# ============================================================

def dfs_disconnected(graph):

    visited = set()

    for node in graph:

        if node not in visited:

            dfs(graph, node, visited)


graph2 = {
    0: [1],
    1: [0],

    2: [3],
    3: [2],

    4: []
}

print("Disconnected DFS:")

dfs_disconnected(graph2)

print()


# ============================================================
# 5. COUNT CONNECTED COMPONENTS USING DFS
# ============================================================

def count_components(graph):

    visited = set()

    count = 0

    for node in graph:

        if node not in visited:

            count += 1

            dfs(graph, node, visited)

    return count


print("Connected Components:")

print(count_components(graph2))


# ============================================================
# 6. DFS - FIND ANY PATH
# ============================================================
#
# DFS does NOT guarantee shortest path.
#
# But it can find a path.
#
# ============================================================

def dfs_find_path(graph, current, target, visited):

    # Mark current node
    visited.add(current)

    # Target found
    if current == target:

        return True

    for neighbour in graph[current]:

        if neighbour not in visited:

            if dfs_find_path(
                graph,
                neighbour,
                target,
                visited
            ):

                return True

    return False


print("Path exists:")

visited = set()

print(
    dfs_find_path(
        graph,
        0,
        5,
        visited
    )
)


# ============================================================
# 7. DFS PATH RECONSTRUCTION
# ============================================================
#
# Store parent of every node.
#
# Then reconstruct path from target -> source.
#
# ============================================================

def dfs_path(graph, current, target, visited, parent):

    visited.add(current)

    # Target reached
    if current == target:

        return True

    for neighbour in graph[current]:

        if neighbour not in visited:

            # Store parent
            parent[neighbour] = current

            if dfs_path(
                graph,
                neighbour,
                target,
                visited,
                parent
            ):

                return True

    return False


def find_path(graph, start, target):

    visited = set()

    parent = {}

    parent[start] = None

    found = dfs_path(
        graph,
        start,
        target,
        visited,
        parent
    )

    if not found:
        return []

    path = []

    current = target

    while current is not None:

        path.append(current)

        current = parent[current]

    path.reverse()

    return path


print("DFS Path:")

print(find_path(graph, 0, 5))


# ============================================================
# 8. CYCLE DETECTION - UNDIRECTED GRAPH
# ============================================================
#
# Important:
#
# For undirected graph we use:
#
#     node
#     parent
#
# If neighbour is:
#
#     visited
#     AND
#     neighbour != parent
#
# => Cycle exists.
#
# ============================================================

def cycle_undirected_dfs(
    graph,
    node,
    parent,
    visited
):

    visited.add(node)

    for neighbour in graph[node]:

        # Not visited
        if neighbour not in visited:

            if cycle_undirected_dfs(
                graph,
                neighbour,
                node,
                visited
            ):

                return True

        # Already visited
        elif neighbour != parent:

            # Not our parent
            # Therefore cycle exists
            return True

    return False


def has_cycle_undirected(graph):

    visited = set()

    # Important for disconnected graph
    for node in graph:

        if node not in visited:

            if cycle_undirected_dfs(
                graph,
                node,
                -1,
                visited
            ):

                return True

    return False


cycle_graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}

print("Undirected Cycle:")

print(
    has_cycle_undirected(
        cycle_graph
    )
)


# ============================================================
# 9. CYCLE DETECTION - DIRECTED GRAPH
# ============================================================
#
# For directed graph:
#
# visited alone is NOT enough.
#
# We use:
#
#     visited
#     recursion stack
#
# OR use a 3-state array:
#
#     0 = not visited
#     1 = currently in DFS path
#     2 = completely processed
#
# ============================================================

def cycle_directed_dfs(
    graph,
    node,
    state
):

    # Mark as currently visiting
    state[node] = 1

    for neighbour in graph[node]:

        # Not visited
        if state[neighbour] == 0:

            if cycle_directed_dfs(
                graph,
                neighbour,
                state
            ):

                return True

        # Currently in current DFS path
        elif state[neighbour] == 1:

            # Back edge -> cycle
            return True

    # Completely processed
    state[node] = 2

    return False


def has_cycle_directed(graph, n):

    # 0 = unvisited
    # 1 = currently visiting
    # 2 = processed

    state = [0] * n

    for node in range(n):

        if state[node] == 0:

            if cycle_directed_dfs(
                graph,
                node,
                state
            ):

                return True

    return False


directed_graph = {
    0: [1],
    1: [2],
    2: [0]
}

print("Directed Cycle:")

print(
    has_cycle_directed(
        directed_graph,
        3
    )
)


# ============================================================
# 10. DFS ON GRID / MATRIX
# ============================================================
#
# Very important for:
#
#     Number of Islands
#     Flood Fill
#     Connected cells
#     Maze problems
#
# ============================================================

def dfs_grid(
    grid,
    r,
    c,
    visited
):

    rows = len(grid)
    cols = len(grid[0])

    # Boundary check
    if r < 0 or r >= rows:
        return

    if c < 0 or c >= cols:
        return

    # Already visited
    if (r, c) in visited:
        return

    # Mark visited
    visited.add((r, c))

    # 4 directions
    directions = [
        (-1, 0),  # UP
        (1, 0),   # DOWN
        (0, -1),  # LEFT
        (0, 1)    # RIGHT
    ]

    for dr, dc in directions:

        nr = r + dr
        nc = c + dc

        dfs_grid(
            grid,
            nr,
            nc,
            visited
        )


grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]

visited = set()

print("Grid DFS:")

dfs_grid(
    grid,
    0,
    0,
    visited
)

print(visited)


# ============================================================
# 11. NUMBER OF ISLANDS
# ============================================================
#
# Classic LeetCode problem.
#
# 1 = land
# 0 = water
#
# Every time we find a new 1:
#
#     count += 1
#     DFS all connected 1s
#
# ============================================================

def number_of_islands(grid):

    rows = len(grid)
    cols = len(grid[0])

    def dfs(r, c):

        # Boundary check
        if r < 0 or r >= rows:
            return

        if c < 0 or c >= cols:
            return

        # Water
        if grid[r][c] == "0":
            return

        # Mark as visited
        grid[r][c] = "0"

        # Four directions
        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)

    count = 0

    for r in range(rows):

        for c in range(cols):

            if grid[r][c] == "1":

                count += 1

                # Remove entire island
                dfs(r, c)

    return count


island_grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"],
    ["0", "0", "0", "0"]
]

print("Number of Islands:")

print(
    number_of_islands(
        island_grid
    )
)


# ============================================================
# 12. FLOOD FILL
# ============================================================
#
# Start from a cell.
#
# Change all connected cells having
# the same original color.
#
# ============================================================

def flood_fill(
    image,
    sr,
    sc,
    new_color
):

    rows = len(image)
    cols = len(image[0])

    original_color = image[sr][sc]

    # Nothing to change
    if original_color == new_color:
        return image

    def dfs(r, c):

        # Boundary
        if r < 0 or r >= rows:
            return

        if c < 0 or c >= cols:
            return

        # Different color
        if image[r][c] != original_color:
            return

        # Change color
        image[r][c] = new_color

        # Four directions
        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)

    dfs(sr, sc)

    return image


image = [
    [1, 1, 1],
    [1, 1, 0],
    [1, 0, 1]
]

print("Flood Fill:")

print(
    flood_fill(
        image,
        1,
        1,
        2
    )
)


# ============================================================
# 13. TOPOLOGICAL SORT USING DFS
# ============================================================
#
# Works for DIRECTED graph.
#
# Idea:
#
# DFS node
#     ↓
# DFS neighbours
#     ↓
# Add node to stack
#
# Finally reverse stack.
#
# ============================================================

def topo_dfs(
    graph,
    node,
    visited,
    stack
):

    visited.add(node)

    for neighbour in graph[node]:

        if neighbour not in visited:

            topo_dfs(
                graph,
                neighbour,
                visited,
                stack
            )

    # Add AFTER processing neighbours
    stack.append(node)


def topological_sort_dfs(graph, n):

    visited = set()

    stack = []

    for node in range(n):

        if node not in visited:

            topo_dfs(
                graph,
                node,
                visited,
                stack
            )

    # Reverse order
    stack.reverse()

    return stack


dag = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

print("Topological Sort using DFS:")

print(
    topological_sort_dfs(
        dag,
        4
    )
)


# ============================================================
# 14. TOPOLOGICAL SORT + CYCLE DETECTION
# ============================================================
#
# If a directed graph contains a cycle,
# topological ordering is impossible.
#
# We use 3 states:
#
# 0 = unvisited
# 1 = currently visiting
# 2 = completely processed
#
# ============================================================

def topo_cycle_dfs(
    graph,
    node,
    state,
    stack
):

    # Currently visiting
    state[node] = 1

    for neighbour in graph[node]:

        # Not visited
        if state[neighbour] == 0:

            if topo_cycle_dfs(
                graph,
                neighbour,
                state,
                stack
            ):

                return True

        # Back edge
        elif state[neighbour] == 1:

            return True

    # Finished
    state[node] = 2

    stack.append(node)

    return False


def topological_sort_with_cycle(
    graph,
    n
):

    state = [0] * n

    stack = []

    for node in range(n):

        if state[node] == 0:

            if topo_cycle_dfs(
                graph,
                node,
                state,
                stack
            ):

                # Cycle exists
                return []

    stack.reverse()

    return stack


print("Topological Sort + Cycle Detection:")

print(
    topological_sort_with_cycle(
        dag,
        4
    )
)


# ============================================================
# 15. BIPARTITE GRAPH USING DFS
# ============================================================
#
# A graph is bipartite if we can color it
# using TWO colors such that adjacent nodes
# have different colors.
#
# Colors:
#
#     -1 = not colored
#      0 = color 0
#      1 = color 1
#
# ============================================================

def is_bipartite(graph, n):

    color = [-1] * n

    def dfs(node, current_color):

        color[node] = current_color

        for neighbour in graph[node]:

            # Not colored
            if color[neighbour] == -1:

                # Give opposite color
                if not dfs(
                    neighbour,
                    1 - current_color
                ):

                    return False

            # Same color as current node
            elif color[neighbour] == color[node]:

                return False

        return True

    # Graph may be disconnected
    for node in range(n):

        if color[node] == -1:

            if not dfs(node, 0):

                return False

    return True


bipartite_graph = {
    0: [1, 3],
    1: [0, 2],
    2: [1, 3],
    3: [0, 2]
}

print("Bipartite:")

print(
    is_bipartite(
        bipartite_graph,
        4
    )
)


# ============================================================
# 16. DFS ENTRY TIME / EXIT TIME
# ============================================================
#
# Useful for understanding DFS deeply.
#
# entry[node] = when DFS enters node
#
# exit[node] = when DFS finishes node
#
# ============================================================

def dfs_times(graph, start):

    visited = set()

    entry = {}
    exit_time = {}

    timer = [0]

    def dfs(node):

        visited.add(node)

        # Entry time
        timer[0] += 1

        entry[node] = timer[0]

        for neighbour in graph[node]:

            if neighbour not in visited:

                dfs(neighbour)

        # Exit time
        timer[0] += 1

        exit_time[node] = timer[0]

    dfs(start)

    return entry, exit_time


print("DFS Entry / Exit Time:")

entry, exit_time = dfs_times(
    graph,
    0
)

print("Entry:", entry)
print("Exit :", exit_time)


# ============================================================
# 17. DFS ITERATIVE WITH PATH
# ============================================================
#
# Sometimes recursion is not preferred.
#
# Stack can store:
#
#     (node, path)
#
# ============================================================

def dfs_iterative_path(
    graph,
    start,
    target
):

    stack = [(start, [start])]

    visited = set()

    while stack:

        node, path = stack.pop()

        if node == target:

            return path

        if node in visited:
            continue

        visited.add(node)

        for neighbour in graph[node]:

            if neighbour not in visited:

                stack.append(
                    (
                        neighbour,
                        path + [neighbour]
                    )
                )

    return []


print("Iterative DFS Path:")

print(
    dfs_iterative_path(
        graph,
        0,
        5
    )
)


# ============================================================
#                    DFS CHEAT SHEET
# ============================================================

"""
============================================================
1. BASIC DFS
============================================================

visited = set()

def dfs(node):

    visited.add(node)

    for neighbour in graph[node]:

        if neighbour not in visited:

            dfs(neighbour)


============================================================
2. ITERATIVE DFS
============================================================

stack = [start]

while stack:

    node = stack.pop()

    if node in visited:
        continue

    visited.add(node)

    for neighbour in graph[node]:

        if neighbour not in visited:

            stack.append(neighbour)


============================================================
3. DISCONNECTED GRAPH
============================================================

for node in graph:

    if node not in visited:

        dfs(node)


============================================================
4. UNDIRECTED CYCLE
============================================================

dfs(node, parent)

if neighbour not visited:

    dfs(neighbour, node)

elif neighbour != parent:

    cycle exists


============================================================
5. DIRECTED CYCLE
============================================================

state:

0 -> not visited
1 -> currently in DFS
2 -> completely processed

if state[neighbour] == 1:

    cycle exists


============================================================
6. TOPOLOGICAL SORT
============================================================

DFS neighbours first

then:

stack.append(node)

finally:

stack.reverse()


============================================================
7. GRID DFS
============================================================

directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

dfs(r, c)


============================================================
8. NUMBER OF ISLANDS
============================================================

if grid[r][c] == "1":

    count += 1

    dfs(r, c)


============================================================
9. FLOOD FILL
============================================================

dfs(start)

change current cell

dfs(
    up,
    down,
    left,
    right
)


============================================================
10. BIPARTITE
============================================================

color[node] = 0 or 1

neighbour gets:

1 - color[node]

If neighbour already has same color:

    NOT BIPARTITE


============================================================
IMPORTANT DIFFERENCE
============================================================

BFS:
    Queue

DFS:
    Stack / Recursion


BFS:
    Shortest path in unweighted graph

DFS:
    Does NOT guarantee shortest path


BFS:
    Level by level

DFS:
    Go deep first


Both:
    O(V + E)


============================================================
MOST IMPORTANT DFS PATTERNS
============================================================

1. Basic DFS
2. Disconnected DFS
3. Undirected cycle
4. Directed cycle
5. Grid DFS
6. Number of Islands
7. Flood Fill
8. Topological Sort
9. Bipartite Graph
10. Path + Parent
"""