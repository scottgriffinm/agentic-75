from collections import deque

WAYS = "NESW"
STEPS = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
TURNS = {"L": -1, "R": 1}


def move(place, command):
    """Where a robot ends up if nothing is in its way."""
    row, column, facing = place
    if command == "F":
        down, right = STEPS[facing]
        return row + down, column + right, facing
    return row, column, WAYS[(WAYS.index(facing) + TURNS[command]) % 4]


class Warehouse:
    def __init__(self, rows):
        """rows is a list such as ["..#", "..."], where # is a shelf."""
        self.floor = {(r, c) for r, row in enumerate(rows) for c, square in enumerate(row) if square != "#"}
        self.robots = {}

    def add(self, name, row, column, facing):
        """Put a robot on a free square. facing is N, E, S or W, and row 0 is in the north."""
        if name in self.robots or facing not in STEPS or (row, column) not in self.floor - self.taken():
            raise ValueError("Can't put a robot there")
        self.robots[name] = (row, column, facing)

    def taken(self, but=None):
        return {place[:2] for name, place in self.robots.items() if name != but}

    def where(self, name):
        """Return the row, the column and the way a robot is facing, such as (0, 1, "E")."""
        return self.robots[name]

    def send(self, name, commands):
        """Drive a robot with commands such as "FFRF"."""
        self.send_all({name: commands})

    def send_all(self, commands):
        """Drive several robots at the same time, such as {"Ada": "FF", "Ben": "LF"}."""
        if not commands.keys() <= self.robots.keys() or set("".join(commands.values())) - set("FLR"):
            raise ValueError("Unknown robot or command")
        for step in range(max(map(len, commands.values()), default=0)):
            self.step({name: line[step] for name, line in commands.items() if step < len(line)})

    def step(self, commands):
        """Everyone moves, then whoever is in someone's way goes back, until nobody is."""
        before = self.robots
        after = {name: move(place, commands[name]) if name in commands else place for name, place in before.items()}
        while blocked := {name for name in after if after[name] != before[name] and self.crashes(name, before, after)}:
            after.update({name: before[name] for name in blocked})
        self.robots = after

    def crashes(self, name, before, after):
        goal = after[name][:2]
        if goal not in self.floor:
            return True
        others = [other for other in after if other != name]
        if any(after[other][:2] == goal for other in others):
            return True
        return any(before[other][:2] == goal and after[other][:2] == before[name][:2] for other in others)

    def path(self, name, row, column):
        """The shortest commands that bring a robot to a square, or None if it can't get there."""
        free = self.floor - self.taken(but=name)
        start = self.robots[name]
        ways = {start: ""}
        waiting = deque([start])
        while waiting:
            place = waiting.popleft()
            if place[:2] == (row, column):
                return ways[place]
            for command in "FLR":
                following = move(place, command)
                if following not in ways and following[:2] in free:
                    ways[following] = ways[place] + command
                    waiting.append(following)
        return None
