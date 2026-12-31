import people
import store

LEVELS = ["view", "edit"]


def level(person, document):
    """What someone can do with a document, which is None, "view" or "edit"."""
    if document.owner == person or document.team is not None and document.team == people.team(person):
        return "edit"
    given = [place.shared[person] for place in places(document) if person in place.shared]
    return max(given, key=LEVELS.index, default=None)


def places(document):
    """The document, then the folder it's in, then the folder around that one."""
    place = document
    while place is not None:
        yield place
        place = store.find_folder(place.folder)


def can_open(person, document):
    return level(person, document) is not None
