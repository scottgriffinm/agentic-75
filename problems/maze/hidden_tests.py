def drive(rows, *battery):
    """Drive the answer and return the seconds it takes, or None when it isn't a way out."""
    moves = maze.solve(rows, *battery)
    if moves is None:
        return None
    left = full = battery[0] if battery else 10 ** 9
    row = next(i for i, squares in enumerate(rows) if "S" in squares)
    column, seconds = rows[row].index("S"), 0
    for move in moves:
        down, right = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}[move]
        row, column = row + down, column + right
        assert 0 <= row < len(rows) and 0 <= column < len(rows[0]) and rows[row][column] != "#"
        cost = 5 if rows[row][column] == "~" else 1
        left, seconds = left - cost, seconds + cost
        assert left >= 0
        if rows[row][column] == "+":
            left = full
    assert rows[row][column] == "E"
    return seconds


@check(1, "Shortest way")
def crosses_an_open_room():
    return drive(["S   ", "    ", "    ", "   E"]) == 6


@check(1, "Shortest way")
def goes_straight_ahead():
    return drive(["     ", "S   E", "     "]) == 4


@check(1, "Shortest way")
def picks_the_shorter_of_two_ways():
    return drive(["       ", " ##### ", "S#   #E", " # # # ", "   #   "]) == 10


@check(1, "Any maze")
def says_when_there_is_no_way_out():
    return maze.solve(["  #  ", "S #E ", "  #  "]) is None


@check(1, "Any maze")
def finishes_in_a_warehouse():
    return drive(["S" + " " * 99] + [" " * 100] * 98 + [" " * 99 + "E"]) == 198


@check(2, "Mud")
def drives_around_a_muddy_square():
    return drive(["S~E", "   "]) == 4


@check(2, "Mud")
def drives_through_mud_when_that_is_quicker():
    return drive(["S~E", " # ", " # ", " # ", "   "]) == 6


@check(2, "Mud")
def finds_a_later_but_quicker_way():
    return drive(["S~  E", " ### ", "     "]) == 8


@check(2, "Mud")
def crosses_a_muddy_warehouse():
    return drive(["S" + " " * 99] + ["~" * 99 + " "] * 98 + ["~" * 99 + "E"]) == 198


@check(3, "Battery")
def stops_when_nothing_is_in_reach():
    return maze.solve(["S     E"], 5) is None


@check(3, "Battery")
def may_arrive_with_an_empty_battery():
    return drive(["S     E"], 6) == 6


@check(3, "Battery")
def mud_uses_five_seconds():
    return maze.solve(["S~ E"], 6) is None and drive(["S~ E"], 7) == 7


@check(3, "Battery")
def never_runs_out_without_a_second_argument():
    return drive(["S" + " " * 60 + "E"]) == 61


@check(3, "Chargers")
def takes_a_longer_way_past_a_charger():
    return drive(["S    E", "  +   "], 5) == 5 and drive(["S     E", "  +    "], 5) == 8


@check(3, "Chargers")
def goes_to_a_charger_and_comes_back():
    return drive(["##+#####", "S      E"], 6) == 9


@check(3, "Chargers")
def uses_several_chargers():
    return drive(["S  +  +  E"], 3) == 9


@check(3, "Chargers")
def gives_up_when_chargers_do_not_help():
    return maze.solve(["+S+     E", "         "], 5) is None


@check(3, "Chargers")
def searches_a_warehouse_with_chargers():
    rows = ["S" + " " * 39] + [" " * 40] * 38 + [" " * 39 + "E"]
    rows[20] = "+" * 40
    return drive(rows, 60) == 78
