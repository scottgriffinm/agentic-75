"""A stand-in for a file on disk. It is still there after a restart."""
from copy import deepcopy

_entries = []


def append(entry):
    """Add an entry, such as a dict, at the end."""
    _entries.append(deepcopy(entry))


def entries():
    """Return every entry, oldest first."""
    return deepcopy(_entries)


def clear():
    _entries.clear()
