# AI Pathfinder - Uninformed Search Algorithms Visualizer

## What This Program Does

This program shows you how different AI search algorithms explore a grid to find a path from **S (Start)** to **T (Target)**, while avoiding walls and randomly appearing obstacles. Every step of the search is animated so you can see exactly how each algorithm thinks.

---

## How To Install Dependencies

You only need Python and Matplotlib. Run this command:

```bash
pip install matplotlib
```

That's it! No other libraries needed (collections and heapq are built into Python).

---

## How To Run The Program

1. Open a terminal/command prompt
2. Navigate to the folder containing `pathfinder.py`
3. Run:

```bash
python pathfinder.py
```

4. When prompted, type a number (1–6) and press Enter
5. The GUI window will open and animate the search

---

## Algorithm Explanations

### 1. BFS — Breadth-First Search
**How it works:** BFS explores all nodes at the current "distance" before going further. Imagine ripples spreading out from a stone dropped in water — it checks all nearby cells first, then slightly further cells, and so on.

**Pros:**
- Always finds the shortest path (fewest steps)
- Simple to understand and implement

**Cons:**
- Uses a lot of memory (stores all frontier nodes)
- Can be slow on large grids

---

### 2. DFS — Depth-First Search
**How it works:** DFS goes as far as possible in one direction before backtracking. Imagine following a maze by always turning right — you go deep until you hit a dead end, then back up and try a different branch.

**Pros:**
- Uses very little memory
- Can be fast if the target happens to be along the first path tried

**Cons:**
- Does NOT guarantee shortest path
- Can get stuck going the "wrong" direction for a long time

---

### 3. UCS — Uniform Cost Search
**How it works:** UCS always expands the node with the lowest total travel cost. On a flat grid, straight moves cost 1 and diagonal moves cost ~1.41 (because diagonals are longer in real life — Pythagorean theorem!).

**Pros:**
- Finds the optimal (lowest cost) path
- Works well when moves have different costs

**Cons:**
- Slower than BFS on grids where all costs are equal
- More complex to implement (needs a priority queue)

---

### 4. DLS — Depth-Limited Search
**How it works:** DLS is DFS with a hard limit — it will not explore beyond a set depth (distance from start). This prevents DFS from going infinitely deep.

**Pros:**
- Uses little memory
- Useful when you know roughly how far the target is

**Cons:**
- If depth limit is too small, it misses the target entirely
- If too large, it wastes time like regular DFS

---

### 5. IDDFS — Iterative Deepening DFS
**How it works:** IDDFS runs DLS over and over, increasing the depth limit by 1 each time (try depth 1, then depth 2, then depth 3...). This combines BFS's guarantee of shortest path with DFS's low memory use.

**Pros:**
- Finds shortest path (like BFS)
- Uses very little memory (like DFS)
- Best of both worlds!

**Cons:**
- Re-explores nodes many times (each new depth limit starts over)
- Slightly slower in practice due to repeated work

---

### 6. Bidirectional Search
**How it works:** Two BFS searches run at the same time — one from Start going forward, one from Target going backward. When the two searches meet in the middle, the path is complete. This is like two people walking towards each other to meet halfway.

**Pros:**
- Much faster than regular BFS on large grids
- The "meeting in the middle" dramatically reduces nodes explored

**Cons:**
- More complex to implement
- Tricky to handle when the paths need to be joined

---

## Color Guide

| Color | Meaning |
|-------|---------|
| 🟩 Green | Start (S) |
| 🟥 Red | Target (T) |
| ⬛ Dark Blue | Wall |
| 🟧 Orange | Frontier (waiting to be explored) |
| 🔵 Light Blue | Explored (already visited) |
| 🟣 Purple | Final Path |
| 🟫 Dark Red | New Dynamic Obstacle |

---

## Test Scenarios

### Best Case
- Small grid (e.g., change GRID_ROWS and GRID_COLS to 8)
- Low wall density (change WALL_CHANCE to 0.05)
- Target is close to Start
- Result: BFS finds the path in very few steps

### Worst Case
- Large grid (e.g., change to 20x20)
- High wall density (change WALL_CHANCE to 0.35)
- Target is in the opposite corner
- Result: Algorithm explores most of the grid before finding the path (or fails if completely blocked)

---

## Changing Settings

Open `pathfinder.py` and change these values near the top:

```python
GRID_ROWS = 15          # Height of grid
GRID_COLS = 15          # Width of grid
WALL_CHANCE = 0.20      # 0.0 = no walls, 1.0 = all walls
OBSTACLE_SPAWN_CHANCE = 0.05   # Chance of new wall each step
ANIMATION_DELAY = 0.08  # Seconds between steps (lower = faster)
```
