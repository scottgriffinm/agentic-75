"""Where the documents are saved."""

_documents = {}
_folders = {}


class Document:
    def __init__(self, id, owner, title, text, team):
        self.id = id
        self.owner = owner
        self.title = title
        self.text = text
        self.team = team
        self.comments = []
        self.shared = {}
        self.folder = None


class Folder:
    def __init__(self, id, owner, title, folder):
        self.id = id
        self.owner = owner
        self.title = title
        self.shared = {}
        self.folder = folder


def add(owner, title, text, team):
    document = Document(len(_documents) + 1, owner, title, text, team)
    _documents[document.id] = document
    return document


def add_folder(owner, title, inside):
    folder = Folder(len(_folders) + 1, owner, title, inside)
    _folders[folder.id] = folder
    return folder


def find(id):
    return _documents.get(id)


def find_folder(id):
    return _folders.get(id)


def every():
    return list(_documents.values())


def clear():
    _documents.clear()
    _folders.clear()
