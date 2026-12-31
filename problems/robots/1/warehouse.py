class Warehouse:
    def __init__(self, rows):
        """rows is a list such as ["..#", "..."], where # is a shelf."""
        raise NotImplementedError

    def add(self, name, row, column, facing):
        """Put a robot on a free square. facing is N, E, S or W, and row 0 is in the north."""
        raise NotImplementedError

    def send(self, name, commands):
        """Drive a robot with commands such as "FFRF"."""
        raise NotImplementedError

    def where(self, name):
        """Return the row, the column and the way a robot is facing, such as (0, 1, "E")."""
        raise NotImplementedError
