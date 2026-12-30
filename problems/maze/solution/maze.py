from heapq import heappop, heappush

MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def find(maze, square):
    for row, squares in enumerate(maze):
        if square in squares:
            return row, squares.index(square)


def solve(maze, battery=None):
    """Return the quickest moves from S to E, or None when there is no way out."""
    full = float("inf") if battery is None else battery
    waiting, most_left = [(0, -full, "", find(maze, "S"))], {}
    while waiting:
        seconds, left, moves, (row, column) = heappop(waiting)
        left = -left
        if most_left.get((row, column), -1) >= left:
            continue
        most_left[row, column] = left
        if maze[row][column] == "E":
            return moves
        for move, (down, right) in MOVES.items():
            r, c = row + down, column + right
            if not (0 <= r < len(maze) and 0 <= c < len(maze[0])) or maze[r][c] == "#":
                continue
            cost = 5 if maze[r][c] == "~" else 1
            if left - cost < 0:
                continue
            after = full if maze[r][c] == "+" else left - cost
            heappush(waiting, (seconds + cost, -after, moves + move, (r, c)))
    return None
