"""A card game. Take three cards that add up to 18, until the table is empty."""
import random
from itertools import combinations

TARGET = 18


def shuffled(seed=None):
    """The 33 cards of the game, which are three of every number from 1 to 11."""
    cards = [number for number in range(1, 12) for _ in range(3)]
    random.Random(seed).shuffle(cards)
    return cards


def daily(day):
    """The cards for one day, such as "2027-01-31". There's always a way to win."""
    order = random.Random(day)
    while True:
        cards = shuffled(order.random())
        if can_win(Game(cards), set()):
            return cards


def can_win(game, lost):
    if game.won():
        return True
    state = tuple(sorted(game.table))
    if state in lost:
        return False
    for move in game.moves():
        after = Game(game.table + game.deck)
        after.take(move)
        if can_win(after, lost):
            return True
    lost.add(state)
    return False


class Game:
    def __init__(self, cards):
        self.table = cards[:9]
        self.deck = cards[9:]
        self.taken = []

    def moves(self):
        """Every way to take three cards, as positions on the table such as (0, 3, 7)."""
        return [move for move in combinations(range(len(self.table)), 3) if self.adds_up(move)]

    def adds_up(self, move):
        return sum(self.table[position] for position in move) == TARGET

    def take(self, move):
        """Take three cards. New ones from the deck go to the end of the table."""
        if tuple(sorted(move)) not in self.moves():
            raise ValueError("Take three different cards that add up to 18")
        self.taken += [self.table[position] for position in move]
        self.table = [card for position, card in enumerate(self.table) if position not in move]
        self.table += self.deck[:3]
        self.deck = self.deck[3:]

    def over(self):
        return not self.moves()

    def won(self):
        return not self.table
