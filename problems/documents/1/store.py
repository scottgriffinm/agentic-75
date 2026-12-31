"""Where the documents are saved."""

_documents = {}


class Document:
    def __init__(self, id, owner, title, text, team):
        self.id = id
        self.owner = owner
        self.title = title
        self.text = text
        self.team = team
        self.comments = []


def add(owner, title, text, team):
    document = Document(len(_documents) + 1, owner, title, text, team)
    _documents[document.id] = document
    return document


def find(id):
    return _documents.get(id)


def every():
    return list(_documents.values())


def clear():
    _documents.clear()
