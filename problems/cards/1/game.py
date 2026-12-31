"""A card game. Take three cards that add up to 18, until the table is empty."""
import random
from itertools import combinations

TARGET = 18


def shuffled(seed=None):
    """The 33 cards of the game, which are three of every number from 1 to 11."""
    cards = [number for number in range(1, 12) for _ in range(3)]
    random.Random(seed).shuffle(cards)
    return cards


class Game:
    def __init__(self, cards):
        self.table = cards[:9]
        self.deck = cards[9:]
        self.taken = []

    def moves(self):
        """Every way to take three cards, as positions on the table such as (0, 3, 7)."""
        found = []
        for a, b in combinations(range(len(self.table)), 2):
            missing = TARGET - self.table[a] - self.table[b]
            if missing in self.table and missing not in (self.table[a], self.table[b]):
                c = self.table.index(missing)
                if c > b:
                    found.append((a, b, c))
        return found

    def take(self, move):
        """Take three cards. New ones from the deck go to the end of the table."""
        cards = [self.table[position] for position in move]
        if sum(cards) != TARGET:
            raise ValueError("These cards don't add up to 18")
        self.taken += cards
        self.table = [card for position, card in enumerate(self.table) if position not in move]
        self.table += self.deck[:3]
        self.deck = self.deck[3:]

    def over(self):
        return not self.moves()

    def won(self):
        return not self.table
