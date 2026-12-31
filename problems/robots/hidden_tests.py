def rows(*lines):
    return warehouse.Warehouse(list(lines))


def fails(action):
    try:
        action()
    except ValueError:
        return True
    return False


def drive(w, name, commands):
    """Drive one robot, and make sure that no step goes through a shelf or another robot."""
    for command in commands:
        before = w.where(name)
        w.send(name, command)
        if w.where(name) == before:
            return False
    return True


@check(1, "Driving")
def turns_all_the_way_around():
    w = rows("...", "...", "...")
    w.add("a", 1, 1, "N")
    seen = []
    for command in "RRRRLLLL":
        w.send("a", command)
        seen.append(w.where("a")[2])
    return "".join(seen) == "ESWNWSEN" and tuple(w.where("a")[:2]) == (1, 1)


@check(1, "Driving")
def goes_on_after_a_shelf():
    w = rows(".#", "..")
    w.add("a", 0, 0, "E")
    w.send("a", "FFRFLF")
    return tuple(w.where("a")) == (1, 1, "E")


@check(1, "Driving")
def stays_inside_the_warehouse():
    w = rows("..", "..")
    w.add("a", 0, 0, "N")
    w.send("a", "FLFLFFF")
    return tuple(w.where("a")) == (1, 0, "S")


@check(1, "Mistakes")
def a_wrong_command_moves_nothing():
    w = rows("....")
    w.add("a", 0, 0, "E")
    return fails(lambda: w.send("a", "FFX")) and tuple(w.where("a")) == (0, 0, "E")


@check(1, "Mistakes")
def robots_start_on_a_free_square():
    w = rows(".#")
    w.add("a", 0, 0, "E")
    return all(fails(lambda: w.add("b", 0, column, "E")) for column in (0, 1, 2, -1))


@check(2, "Several robots")
def everyone_moves_at_once():
    w = rows("....")
    w.add("a", 0, 0, "E")
    w.add("b", 0, 1, "E")
    w.send_all({"a": "FF", "b": "FF"})
    return tuple(w.where("a")[:2]) == (0, 2) and tuple(w.where("b")[:2]) == (0, 3)


@check(2, "Several robots")
def the_order_does_not_matter():
    w = rows("....")
    w.add("b", 0, 1, "E")
    w.add("a", 0, 0, "E")
    w.send_all({"b": "FF", "a": "FF"})
    return tuple(w.where("a")[:2]) == (0, 2) and tuple(w.where("b")[:2]) == (0, 3)


@check(2, "Several robots")
def a_shorter_list_just_ends():
    w = rows("...", "...")
    w.add("a", 0, 0, "E")
    w.add("b", 1, 0, "E")
    w.send_all({"a": "F", "b": "FF"})
    return tuple(w.where("a")[:2]) == (0, 1) and tuple(w.where("b")[:2]) == (1, 2)


@check(2, "Several robots")
def one_wrong_command_stops_everyone():
    w = rows("....", "....")
    w.add("a", 0, 0, "E")
    w.add("b", 1, 0, "E")
    failed = fails(lambda: w.send_all({"a": "FF", "b": "FX"}))
    return failed and tuple(w.where("a")) == (0, 0, "E") and tuple(w.where("b")) == (1, 0, "E")


@check(2, "Crashes")
def two_robots_want_the_same_square():
    w = rows("...")
    w.add("a", 0, 0, "E")
    w.add("b", 0, 2, "W")
    w.send_all({"a": "F", "b": "F"})
    return tuple(w.where("a")[:2]) == (0, 0) and tuple(w.where("b")[:2]) == (0, 2)


@check(2, "Crashes")
def robots_cannot_swap_places():
    w = rows("..")
    w.add("a", 0, 0, "E")
    w.add("b", 0, 1, "W")
    w.send_all({"a": "F", "b": "F"})
    return tuple(w.where("a")[:2]) == (0, 0) and tuple(w.where("b")[:2]) == (0, 1)


@check(2, "Crashes")
def a_whole_line_waits_for_the_first():
    w = rows("...#")
    for n, name in enumerate("abc"):
        w.add(name, 0, n, "E")
    w.send_all({"a": "F", "b": "F", "c": "F"})
    return [w.where(name)[1] for name in "abc"] == [0, 1, 2]


@check(2, "Crashes")
def a_parked_robot_is_in_the_way():
    w = rows("...")
    w.add("a", 0, 0, "E")
    w.add("b", 0, 1, "E")
    w.send("a", "FF")
    return tuple(w.where("a")[:2]) == (0, 0) and tuple(w.where("b")[:2]) == (0, 1)


@check(3, "Finding the way")
def turns_count_too():
    w = rows("....", ".##.", "....")
    w.add("a", 0, 0, "S")
    commands = w.path("a", 2, 3)
    return len(commands) == 6 and drive(w, "a", commands) and tuple(w.where("a")[:2]) == (2, 3)


@check(3, "Finding the way")
def drives_around_other_robots():
    w = rows("...", "...")
    w.add("a", 0, 0, "E")
    w.add("b", 0, 1, "E")
    commands = w.path("a", 0, 2)
    return len(commands) == 7 and drive(w, "a", commands) and tuple(w.where("a")[:2]) == (0, 2)


@check(3, "Finding the way")
def says_when_there_is_no_way():
    w = rows(".#.")
    w.add("a", 0, 0, "E")
    return w.path("a", 0, 2) is None and w.path("a", 0, 1) is None and w.path("a", 5, 5) is None


@check(3, "Finding the way")
def a_square_that_is_taken():
    w = rows("..", "..")
    w.add("a", 0, 0, "E")
    w.add("b", 1, 1, "E")
    return w.path("a", 1, 1) is None


@check(3, "Finding the way")
def already_there():
    w = rows("..")
    w.add("a", 0, 0, "E")
    return w.path("a", 0, 0) == "" and tuple(w.where("a")) == (0, 0, "E")


@check(3, "Finding the way")
def a_big_warehouse():
    w = warehouse.Warehouse(["." * 100] * 100)
    w.add("a", 0, 0, "E")
    return len(w.path("a", 99, 99)) == 199
