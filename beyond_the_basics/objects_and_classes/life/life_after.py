import random
import subprocess
import time

PROB = 0.3
W, H = 20, 20
ITERS = 50
DELAY = 0.1

OFFSETS = [(-1, -1), (-1, 0), (-1, 1),
           (0, -1), (0, 1),
           (1, -1), (1, 0), (1, 1),
           ]


def count_neighbors(grid, x, y):
    return sum(grid[(y + dy) % H][(x + dx) % W]
               for dx, dy in OFFSETS)


def display_grid(grid):
    for y in range(H):
        for x in range(W):
            print('■' if grid[y][x] else '□', end='')
        print()
    print()


def alive(cell, neighbor_count):
    if cell:
        return 2 <= neighbor_count <= 3
    else:
        return neighbor_count == 3


def next_state(grid):
    return [
        [alive(grid[y][x],
               count_neighbors(grid, x, y)) for x in range(W)]
        for y in range(H)]


if __name__ == "__main__":

    # initialize grid randomly
    grid = [[random.random() < PROB for _ in range(W)]
            for _ in range(H)]

    for _ in range(ITERS):
        subprocess.call('clear')
        display_grid(grid)
        grid = next_state(grid)
        time.sleep(DELAY)
