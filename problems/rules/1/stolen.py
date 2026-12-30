"""Cards that were reported stolen, as digits only."""

_cards = set()


def add(card):
    _cards.add(card)


def is_stolen(card):
    return card in _cards


def clear():
    _cards.clear()
