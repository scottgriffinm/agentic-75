def error(action):
    try:
        action()
    except Exception as problem:
        return type(problem).__name__, str(problem)


def hidden(person, id):
    """Every way to a document gives the same answer as for one that doesn't exist."""
    ways = [
        lambda n: documents.read(person, n),
        lambda n: documents.edit(person, n, "changed"),
        lambda n: documents.comment(person, n, "hello"),
        lambda n: documents.comments(person, n),
    ]
    for way in ways:
        kind, text = error(lambda: way(id)) or ("", "")
        missing, other = error(lambda: way(999))
        if kind != "NotFound" or missing != "NotFound" or text.replace(str(id), "") != other.replace("999", ""):
            return False
    return True


def opens(person, id):
    return error(lambda: documents.read(person, id)) is None


def edits(person, id):
    return error(lambda: documents.edit(person, id, f"by {person}")) is None and documents.read(person, id)["text"] == f"by {person}"


@check(1, "Private documents")
def nobody_else_can_open_them():
    id = documents.create("ana", "Plan", "Secret")
    return hidden("cem", id) and hidden("ben", id)


@check(1, "Private documents")
def nothing_changed():
    id = documents.create("ana", "Plan", "Secret")
    hidden("cem", id)
    return documents.read("ana", id)["text"] == "Secret" and documents.comments("ana", id) == []


@check(1, "Private documents")
def search_does_not_give_them_away():
    documents.create("ana", "Plan", "We buy Acme")
    return documents.search("cem", "acme") == {"count": 0, "titles": []}


@check(1, "Private documents")
def the_home_page_still_works():
    documents.create("ana", "Old")
    documents.create("ben", "Private")
    documents.create("ana", "New")
    return documents.home("ana") == ["New", "Old"]


@check(1, "Team documents")
def the_team_can_use_them():
    id = documents.create("ana", "Plan", for_team=True)
    documents.comment("ben", id, "Nice")
    return edits("ben", id) and documents.comments("ana", id) == [("ben", "Nice")] and hidden("cem", id)


@check(1, "Team documents")
def people_who_leave_cannot_open_them():
    id = documents.create("ana", "Plan", for_team=True)
    people.leave("ben")
    return hidden("ben", id) and documents.home("ben") == []


@check(1, "Team documents")
def people_without_a_team_share_nothing():
    id = documents.create("eva", "Diary", for_team=True)
    return hidden("fay", id) and opens("eva", id)


@check(2, "Sharing")
def someone_who_can_view():
    id = documents.create("ana", "Plan", "Ours")
    documents.share("ana", id, "cem", "view")
    documents.comment("cem", id, "Nice")
    kind, _ = error(lambda: documents.edit("cem", id, "changed")) or ("", "")
    found = documents.search("cem", "plan")["count"] == 1 and documents.home("cem") == ["Plan"]
    return found and kind == "NotAllowed" and documents.read("cem", id)["text"] == "Ours"


@check(2, "Sharing")
def someone_who_can_edit():
    id = documents.create("ana", "Plan")
    documents.share("ana", id, "cem", "edit")
    return edits("cem", id)


@check(2, "Sharing")
def only_the_owner_can_share():
    id = documents.create("ana", "Plan")
    documents.share("ana", id, "cem", "edit")
    kind, _ = error(lambda: documents.share("cem", id, "eva", "view")) or ("", "")
    documents.share("ana", id, "gus", "view")
    stop, _ = error(lambda: documents.stop_sharing("cem", id, "gus")) or ("", "")
    other, _ = error(lambda: documents.share("fay", id, "fay", "edit")) or ("", "")
    return kind == stop == "NotAllowed" and other == "NotFound" and opens("gus", id) and hidden("eva", id) and hidden("fay", id)


@check(2, "Sharing")
def the_owner_can_stop_sharing():
    id = documents.create("ana", "Plan")
    documents.share("ana", id, "cem", "edit")
    documents.stop_sharing("ana", id, "cem")
    return hidden("cem", id) and documents.home("cem") == []


@check(2, "Sharing")
def from_edit_to_view():
    id = documents.create("ana", "Plan")
    documents.share("ana", id, "cem", "edit")
    documents.share("ana", id, "cem", "view")
    return opens("cem", id) and not edits("cem", id)


@check(3, "Folders")
def everything_in_a_shared_folder():
    outer = documents.create_folder("ana", "Work")
    inner = documents.create_folder("ana", "Plans", inside=outer)
    documents.share_folder("ana", outer, "cem", "view")
    id = documents.create("ana", "Plan")
    documents.move("ana", id, inner)
    return opens("cem", id) and not edits("cem", id) and documents.home("cem") == ["Plan"]


@check(3, "Folders")
def moving_it_out_ends_it():
    folder = documents.create_folder("ana", "Work")
    documents.share_folder("ana", folder, "cem", "edit")
    id = documents.create("ana", "Plan")
    documents.move("ana", id, folder)
    before = opens("cem", id)
    documents.move("ana", id, None)
    return before and hidden("cem", id)


@check(3, "Folders")
def the_most_someone_was_given_counts():
    folder = documents.create_folder("ana", "Work")
    first, second = documents.create("ana", "One"), documents.create("ana", "Two")
    for id in (first, second):
        documents.move("ana", id, folder)
    documents.share_folder("ana", folder, "cem", "view")
    documents.share("ana", first, "cem", "edit")
    documents.share_folder("ana", folder, "eva", "edit")
    documents.share("ana", second, "eva", "view")
    return edits("cem", first) and not edits("cem", second) and edits("eva", second)


@check(3, "Folders")
def a_folder_is_not_a_way_in():
    id = documents.create("ana", "Plan")
    documents.share("ana", id, "cem", "edit")
    own = documents.create_folder("cem", "Mine")
    documents.share_folder("cem", own, "fay", "edit")
    first = error(lambda: documents.move("cem", id, own))
    second = error(lambda: documents.share_folder("fay", own, "eva", "view"))
    theirs = documents.create("fay", "Notes")
    third = error(lambda: documents.move("fay", theirs, own))
    return bool(first and second and third) and hidden("fay", id) and documents.home("cem") == ["Plan"]


def setup():
    people.join("ana", "design")
    people.join("ben", "design")
    people.join("cem", "sales")
