import tkinter as tk
from collections import deque
import time

ROWS = 20
COLS = 20

class MazeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Maze Solver (BFS)")

        self.grid = []
        self.mode = "wall"
        self.start = None
        self.end = None

        self.create_controls()
        self.create_grid()

    # ---------------- CONTROLS ----------------
    def create_controls(self):
        frame = tk.Frame(self.root)
        frame.grid(row=ROWS, column=0, columnspan=COLS)

        tk.Button(frame, text="Wall Mode", command=lambda: self.set_mode("wall")).pack(side="left")
        tk.Button(frame, text="Set Start", command=lambda: self.set_mode("start")).pack(side="left")
        tk.Button(frame, text="Set End", command=lambda: self.set_mode("end")).pack(side="left")
        tk.Button(frame, text="Run BFS", command=self.run_bfs).pack(side="left")
        tk.Button(frame, text="Reset", command=self.reset_grid).pack(side="left")

    def set_mode(self, mode):
        self.mode = mode

    # ---------------- GRID ----------------
    def create_grid(self):
        for row in range(ROWS):
            row_cells = []
            for col in range(COLS):
                btn = tk.Button(self.root,
                                width=2,
                                height=1,
                                bg="white",
                                command=lambda r=row, c=col: self.on_cell_click(r, c))
                btn.grid(row=row, column=col)
                row_cells.append(btn)
            self.grid.append(row_cells)

    # ---------------- CLICK HANDLING ----------------
    def on_cell_click(self, row, col):
        if self.mode == "wall":
            self.toggle_wall(row, col)

        elif self.mode == "start":
            if self.start:
                r, c = self.start
                self.grid[r][c]["bg"] = "white"
            self.start = (row, col)
            self.grid[row][col]["bg"] = "green"

        elif self.mode == "end":
            if self.end:
                r, c = self.end
                self.grid[r][c]["bg"] = "white"
            self.end = (row, col)
            self.grid[row][col]["bg"] = "red"

    def toggle_wall(self, row, col):
        color = self.grid[row][col]["bg"]
        if color == "white":
            self.grid[row][col]["bg"] = "black"
        elif color == "black":
            self.grid[row][col]["bg"] = "white"

    # ---------------- RESET ----------------
    def reset_grid(self):
        for row in range(ROWS):
            for col in range(COLS):
                self.grid[row][col]["bg"] = "white"
        self.start = None
        self.end = None

    # ---------------- NEIGHBORS ----------------
    def get_neighbors(self, row, col):
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        neighbors = []

        for dr, dc in directions:
            r, c = row + dr, col + dc
            if 0 <= r < ROWS and 0 <= c < COLS:
                if self.grid[r][c]["bg"] != "black":
                    neighbors.append((r, c))
        return neighbors

    # ---------------- BFS ----------------
    def run_bfs(self):
        if not self.start or not self.end:
            print("Set start and end first!")
            return

        queue = deque([self.start])
        visited = set([self.start])
        parent = {}

        while queue:
            current = queue.popleft()
            r, c = current

            # Visualization
            if current != self.start and current != self.end:
                self.grid[r][c]["bg"] = "blue"

            self.root.update()
            time.sleep(0.02)

            # Goal reached
            if current == self.end:
                self.draw_path(parent)
                return

            # Explore neighbors
            for neighbor in self.get_neighbors(r, c):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

    # ---------------- PATH DRAW ----------------
    def draw_path(self, parent):
        node = self.end

        while node != self.start:
            node = parent[node]
            r, c = node

            if node != self.start:
                self.grid[r][c]["bg"] = "yellow"
                self.root.update()
                time.sleep(0.03)


# ---------------- RUN APP ----------------
root = tk.Tk()
app = MazeApp(root)
root.mainloop()