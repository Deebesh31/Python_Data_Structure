import random
import time
import sys


class PirateTreasure:
    def __init__(self, size=10):
        self.size = size
        self.grid = []
        self.treasure = (size - 1, size - 1)
        self.generate_island()

    def generate_island(self):
        """random island 20% water"""
        for _ in range(self.size):
            row = []
            for _ in range(self.size):
                if random.random() < 0.2:
                    row.append(float('inf'))  # Water
                else:
                    row.append(random.randint(1, 9))  # Terrain difficulty
            self.grid.append(row)

        # Make sure treasure is always accessible
        self.grid[self.treasure[0]][self.treasure[1]] = 1

    def print_cost_table(self):
        """terrain difficulty"""
        print("\n🧭 Island Terrain Cost Map:")
        print("   " + " ".join(f"{j:2}" for j in range(self.size)))
        for i in range(self.size):
            row_str = f"{i:2} "
            for j in range(self.size):
                val = self.grid[i][j]
                if val == float('inf'):
                    row_str += "≈ ".rjust(3)
                else:
                    row_str += f"{val:2} "
            print(row_str)

    def print_map(self, current=None, visited=None):
        """ASCII art map display"""
        print("\n=== PIRATE MAP ===")
        for i in range(self.size):
            for j in range(self.size):
                cell = self.grid[i][j]
                if (i, j) == current:
                    print("⚓", end=" ")
                elif visited and (i, j) in visited:
                    print("·", end=" ")
                elif cell == float('inf'):
                    print("≈", end=" ")
                elif (i, j) == self.treasure:
                    print("✖", end=" ")
                else:
                    print(cell, end=" ")
            print()

    def find_treasure(self, start):
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        dist = {}
        prev = {}
        unvisited = set()

        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j] != float('inf'):
                    dist[(i, j)] = float('inf')
                    unvisited.add((i, j))

        dist[start] = 0
        visited = set()

        while unvisited:
            current = None
            min_dist = float('inf')
            for node in unvisited:
                if dist[node] < min_dist:
                    min_dist = dist[node]
                    current = node

            if current is None:
                break

            if random.random() < 0.02:
                print("\n☠️ Aarrgghh! The Kraken got ye!")
                return None

            if current == self.treasure:
                path = []
                while current in prev:
                    path.append(current)
                    current = prev[current]
                path.append(start)
                path.reverse()
                return path

            try:
                sys.stdout.write("\033[H\033[J")  # Clear screen
            except:
                pass

            self.print_map(current, visited)
            print(f"\nCurrent location: {current} | Distance: {dist[current]}")
            print("Exploring...")
            time.sleep(0.5)

            for di, dj in directions:
                ni, nj = current[0] + di, current[1] + dj
                if 0 <= ni < self.size and 0 <= nj < self.size:
                    if (ni, nj) in unvisited:
                        try:
                            alt = dist[current] + self.grid[ni][nj]
                            if alt < dist[(ni, nj)]:
                                dist[(ni, nj)] = alt
                                prev[(ni, nj)] = current
                        except KeyError:
                            continue

            visited.add(current)
            unvisited.remove(current)

        return None


def get_valid_coords(prompt, size, grid):
    while True:
        try:
            coords = input(prompt).strip().split(",")
            if len(coords) != 2:
                raise ValueError("Must provide 2 values separated by a comma.")
            x, y = int(coords[0]), int(coords[1])
            if not (0 <= x < size and 0 <= y < size):
                raise IndexError("Coordinates are out of bounds.")
            if grid[x][y] == float('inf'):
                raise ValueError("Cannot start on water. Try again.")
            return x, y
        except ValueError as ve:
            print(f"⚠️ {ve}")
        except IndexError as ie:
            print(f"⚠️ {ie}")
        except Exception:
            print("⚠️ Invalid input. Use format: row,col (e.g., 0,0)")


# Game Setup
random.seed(42)
island = PirateTreasure(10)

print("""\
╔════════════════════════════╗
║   PIRATE TREASURE HUNT!    ║
╚════════════════════════════╝
""")

print(f"✖ Treasure is buried at: {island.treasure}")
island.print_cost_table()

# Let player choose a valid start location
start = get_valid_coords("\nEnter your starting coordinates (row,col): ", island.size, island.grid)

# Start = treasure check
if start == island.treasure:
    print("\n🏴‍☠️ You’re already at the treasure!")
    sys.exit(0)

input("\nPress Enter to begin the search...")

# Run search
try:
    path = island.find_treasure(start)
except Exception as e:
    print(f"\nUnexpected error during search: {e}")
    sys.exit(1)

# Results
if path:
    print("\n=== 🪙 TREASURE FOUND! ===")
    print(f"Shortest path ({len(path) - 1} steps):")
    for step in path:
        print(f"→ {step} (cost: {island.grid[step[0]][step[1]]})")
    total = sum(island.grid[i][j] for (i, j) in path)
    print(f"\nTotal difficulty: {total}")
    print("""
    ╭────────────────────╮
    │      YOU WON!      │
    ╰────────────────────╯
    """)
else:
    print("\n💀 No path to treasure found! Better luck next time!")