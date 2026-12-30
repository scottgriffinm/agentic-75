MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def find(maze, square):
    for row, squares in enumerate(maze):
        if square in squares:
            return row, squares.index(square)


def solve(maze):
    """Return the moves from S to E, such as "RRD", or None when there is no way out.

    maze = [
        "S #",
        "  E",
    ]
    """
    start = find(maze, "S")
    waiting, seen = [(start, "")], {start}
    while waiting:
        (row, column), moves = waiting.pop()
        if maze[row][column] == "E":
            return moves
        for move, (down, right) in MOVES.items():
            square = row + down, column + right
            if not (0 <= square[0] < len(maze) and 0 <= square[1] < len(maze[0])):
                continue
            if maze[square[0]][square[1]] != "#" and square not in seen:
                seen.add(square)
                waiting.append((square, moves + move))
    return None
