import time
import os
from collections import deque

maze = [
    ['.', '0', '1', '0'],
    ['1', '0', '1', '0'],
    ['0', '0', '0', 'E']
]

rows, cols = len(maze), len(maze[0])

# cari titik awal
for i in range(rows):
    for j in range(cols):
        if maze[i][j] == '.':
            start = (i, j)

queue = deque([start])
visited = set()
visited.add(start)

directions = [(-1,0),(1,0),(0,-1),(0,1)]

def print_maze():
    for row in maze:
        print(' '.join(row))
    print()

while queue:
    x, y = queue.popleft()

    # animasi (clear layar)
    os.system('cls' if os.name == 'nt' else 'clear')

    if maze[x][y] != '.':
        maze[x][y] = '*'

    print_maze()
    time.sleep(0.5)

    if maze[x][y] == 'E':
        print("Jalan keluar ditemukan!")
        break

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        if 0 <= nx < rows and 0 <= ny < cols:
            if maze[nx][ny] != '1' and (nx, ny) not in visited:
                queue.append((nx, ny))
                visited.add((nx, ny))