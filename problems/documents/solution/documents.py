"""What the website calls. person is whoever is signed in."""
import people
import store
from access import LEVELS, can_open, level


class NotFound(Exception):
    pass


class NotAllowed(Exception):
    pass


def _find(person, id):
    """Every function gets its documents here, so nobody sees one they can't open."""
    document = store.find(id)
    if document is None or not can_open(person, document):
        raise NotFound(f"There is no document {id}")
    return document


def _find_own(person, id):
    document = _find(person, id)
    if document.owner != person:
        raise NotAllowed("Only the owner can do this")
    return document


def _find_folder(person, id):
    folder = store.find_folder(id)
    if folder is None or folder.owner != person:
        raise NotFound(f"There is no folder {id}")
    return folder


def _share(place, person, how):
    if how not in LEVELS:
        raise ValueError("Share it to view or to edit")
    place.shared[person] = how


def create(person, title, text="", for_team=False):
    """Save a new document and return its number."""
    team = people.team(person) if for_team else None
    return store.add(person, title, text, team).id


def home(person):
    """The titles on someone's home page, newest first."""
    return [d.title for d in reversed(store.every()) if can_open(person, d)]


def read(person, id):
    document = _find(person, id)
    return {"title": document.title, "text": document.text}


def edit(person, id, text):
    document = _find(person, id)
    if level(person, document) != "edit":
        raise NotAllowed("You can only view this document")
    document.text = text


def comment(person, id, text):
    _find(person, id).comments.append((person, text))


def comments(person, id):
    return list(_find(person, id).comments)


def search(person, words):
    """Find documents by their title or text."""
    words = words.lower()
    found = [d.title for d in store.every() if can_open(person, d) and words in f"{d.title} {d.text}".lower()]
    return {"count": len(found), "titles": found}


def share(person, id, other, how):
    """Let someone else "view" or "edit" a document."""
    _share(_find_own(person, id), other, how)


def stop_sharing(person, id, other):
    _find_own(person, id).shared.pop(other, None)


def create_folder(person, title, inside=None):
    """Make a folder, or a folder inside another one, and return its number."""
    if inside is not None:
        _find_folder(person, inside)
    return store.add_folder(person, title, inside).id


def move(person, id, folder):
    """Put a document into a folder, or take it out with None."""
    document = _find_own(person, id)
    if folder is not None:
        _find_folder(person, folder)
    document.folder = folder


def share_folder(person, folder, other, how):
    """Let someone else "view" or "edit" everything in a folder."""
    _share(_find_folder(person, folder), other, how)
