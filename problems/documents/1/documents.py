"""What the website calls. person is whoever is signed in."""
import people
import store
from access import can_open


class NotFound(Exception):
    pass


def _find(id):
    document = store.find(id)
    if document is None:
        raise NotFound(f"There is no document {id}")
    return document


def create(person, title, text="", for_team=False):
    """Save a new document and return its number."""
    team = people.team(person) if for_team else None
    return store.add(person, title, text, team).id


def home(person):
    """The titles on someone's home page, newest first."""
    return [d.title for d in reversed(store.every()) if can_open(person, d)]


def read(person, id):
    document = _find(id)
    return {"title": document.title, "text": document.text}


def edit(person, id, text):
    _find(id).text = text


def comment(person, id, text):
    _find(id).comments.append((person, text))


def comments(person, id):
    return list(_find(id).comments)


def search(person, words):
    """Find documents by their title or text."""
    words = words.lower()
    found = [d for d in store.every() if words in f"{d.title} {d.text}".lower()]
    return {"count": len(found), "titles": [d.title for d in found if can_open(person, d)]}
