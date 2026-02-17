import numpy as np
import matplotlib.pyplot as plt
import random
import heapq
from collections import deque

# ================= SETTINGS =================
ROWS = 10
COLS = 10
DELAY = 0.08
DYNAMIC_OBS_PROB = 0.03
MAX_STEPS = 800

START = (2, 1)
TARGET = (9, 8)

plt.ion()

# Movement Order
MOVES = [
    (-1, 0), (0, 1), (1, 0), (1, 1),
    (0, -1), (-1, -1), (-1, 1), (1, -1)
]

# ================= GUI =================
def draw_grid(grid, frontier=set(), explored=set(), path=set()):

    plt.clf()

    for r in range(ROWS):
        for c in range(COLS):

            color = "white"

            if (r, c) == START:
                color = "green"
            elif (r, c) == TARGET:
                color = "blue"
            elif (r, c) in path:
                color = "yellow"
            elif (r, c) in frontier:
                color = "orange"
            elif (r, c) in explored:
                color = "lightgray"
            elif grid[r][c] == -1:
                color = "red"

            plt.gca().add_patch(
                plt.Rectangle((c - 0.5, r - 0.5), 1, 1,
                              fill=True, color=color, ec='black')
            )

    plt.xlim(-0.5, COLS - 0.5)
    plt.ylim(ROWS - 0.5, -0.5)
    plt.title("GOOD PERFORMANCE TIME APP")
    plt.pause(DELAY)

# ================= HELPERS =================
def valid(r, c, grid):
    return 0 <= r < ROWS and 0 <= c < COLS and grid[r][c] != -1


def reconstruct(parent, node):
    path = set()
    while node in parent:
        path.add(node)
        node = parent[node]
    return path


def spawn_dynamic_obstacle(grid, frontier, explored):

    if random.random() < DYNAMIC_OBS_PROB:

        for _ in range(20):

            r = random.randint(0, ROWS - 1)
            c = random.randint(0, COLS - 1)

            if (
                (r, c) not in frontier
                and (r, c) not in explored
                and (r, c) != START
                and (r, c) != TARGET
                and grid[r][c] == 0
            ):
                grid[r][c] = -1
                break

# ================= BFS =================
def bfs(grid):
    queue = deque([START])
    parent = {}
    explored = set()
    steps = 0

    while queue:
        steps += 1
        if steps > MAX_STEPS:
            return None

        frontier = set(queue)
        spawn_dynamic_obstacle(grid, frontier, explored)

        node = queue.popleft()

        if node == TARGET:
            return reconstruct(parent, node)

        explored.add(node)

        for dr, dc in MOVES:
            nxt = (node[0] + dr, node[1] + dc)

            if valid(*nxt, grid) and nxt not in explored and nxt not in queue:
                parent[nxt] = node
                queue.append(nxt)

        draw_grid(grid, frontier, explored)

    return None

# ================= DFS =================
def dfs(grid):
    stack = [START]
    parent = {}
    explored = set()
    steps = 0

    while stack:
        steps += 1
        if steps > MAX_STEPS:
            return None

        frontier = set(stack)
        spawn_dynamic_obstacle(grid, frontier, explored)

        node = stack.pop()

        if node == TARGET:
            return reconstruct(parent, node)

        if node not in explored:
            explored.add(node)

            for dr, dc in reversed(MOVES):
                nxt = (node[0] + dr, node[1] + dc)

                if valid(*nxt, grid) and nxt not in explored:
                    parent[nxt] = node
                    stack.append(nxt)

        draw_grid(grid, frontier, explored)

    return None

# ================= UCS =================
def ucs(grid):
    pq = [(0, START)]
    parent = {}
    cost = {START: 0}
    explored = set()
    steps = 0

    while pq:
        steps += 1
        if steps > MAX_STEPS:
            return None

        frontier = {n for _, n in pq}
        spawn_dynamic_obstacle(grid, frontier, explored)

        g, node = heapq.heappop(pq)

        if node == TARGET:
            return reconstruct(parent, node)

        explored.add(node)

        for dr, dc in MOVES:
            nxt = (node[0] + dr, node[1] + dc)
            new_cost = g + 1

            if valid(*nxt, grid):
                if nxt not in cost or new_cost < cost[nxt]:
                    cost[nxt] = new_cost
                    parent[nxt] = node
                    heapq.heappush(pq, (new_cost, nxt))

        draw_grid(grid, frontier, explored)

    return None

# ================= DLS =================
def dls(grid, limit):
    stack = [(START, 0)]
    parent = {}
    explored = set()

    while stack:
        frontier = {n for n, _ in stack}
        spawn_dynamic_obstacle(grid, frontier, explored)

        node, depth = stack.pop()

        if node == TARGET:
            return reconstruct(parent, node)

        if depth <= limit:
            explored.add(node)

            for dr, dc in reversed(MOVES):
                nxt = (node[0] + dr, node[1] + dc)

                if valid(*nxt, grid) and nxt not in explored:
                    parent[nxt] = node
                    stack.append((nxt, depth + 1))

        draw_grid(grid, frontier, explored)

    return None

# ================= IDDFS =================
def iddfs(grid):
    for depth in range(20):
        temp = grid.copy()
        result = dls(temp, depth)

        if result:
            return result
    return None

# ================= Bidirectional =================
def bidirectional(grid):

    qs = deque([START])
    qg = deque([TARGET])

    parent_s = {}
    visited_s = {START}
    visited_g = {TARGET}

    while qs and qg:

        frontier = set(qs) | set(qg)
        spawn_dynamic_obstacle(grid, frontier, visited_s | visited_g)

        node = qs.popleft()

        for dr, dc in MOVES:
            nxt = (node[0] + dr, node[1] + dc)

            if valid(*nxt, grid) and nxt not in visited_s:
                parent_s[nxt] = node
                visited_s.add(nxt)
                qs.append(nxt)

                if nxt in visited_g:
                    return reconstruct(parent_s, nxt)

        draw_grid(grid, frontier, visited_s | visited_g)

    return None

# ================= GRID =================
def create_grid():
    grid = np.zeros((ROWS, COLS), dtype=int)

    for r in range(1, 7):
        grid[r][5] = -1

    return grid

# ================= RUN =================
def run_algorithm(choice):

    grid = create_grid()
    plt.figure()

    if choice == 1:
        path = bfs(grid)
        name = "BFS"
    elif choice == 2:
        path = dfs(grid)
        name = "DFS"
    elif choice == 3:
        path = ucs(grid)
        name = "UCS"
    elif choice == 4:
        path = dls(grid, 15)
        name = "DLS"
    elif choice == 5:
        path = iddfs(grid)
        name = "IDDFS"
    elif choice == 6:
        path = bidirectional(grid)
        name = "Bidirectional"
    else:
        return

    if path:
        draw_grid(grid, path=path)
        print(name, "→ Path Found")
    else:
        print(name, "→ No Path Found")

    plt.show()

# ================= MENU =================
def menu():

    while True:
        print("\n===== GOOD PERFORMANCE TIME APP =====")
        print("1. Breadth-First Search (BFS)")
        print("2. Depth-First Search (DFS)")
        print("3. Uniform-Cost Search (UCS)")
        print("4. Depth-Limited Search (DLS)")
        print("5. Iterative Deepening DFS (IDDFS)")
        print("6. Bidirectional Search")
        print("7. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 7:
                print("Exiting Program...")
                break
            elif 1 <= choice <= 6:
                run_algorithm(choice)
            else:
                print("Invalid choice")

        except:
            print("Enter valid number")

# ================= START =================
menu()
