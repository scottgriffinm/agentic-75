import copy
import random
import subprocess
import sys
from itertools import combinations


def moves(table):
    return {m for m in combinations(range(len(table)), 3) if sum(table[i] for i in m) == 18}


def rejected(cards, move):
    g = game.Game(cards)
    try:
        g.take(move)
    except ValueError:
        return g.table == cards[:9] and g.taken == []
    return False


def winnable(table, deck, lost):
    if not table:
        return True
    state = tuple(sorted(table))
    if state in lost:
        return False
    for move in moves(table):
        rest = [card for i, card in enumerate(table) if i not in move]
        if winnable(rest + deck[:3], deck[3:], lost):
            return True
    lost.add(state)
    return False


@check(1, "Finding moves")
def two_cards_with_the_same_number():
    return set(game.Game([4, 7, 7]).moves()) == {(0, 1, 2)}


@check(1, "Finding moves")
def three_cards_with_the_same_number():
    return set(game.Game([6, 6, 1, 6]).moves()) == {(0, 1, 3)}


@check(1, "Finding moves")
def every_move_on_100_tables():
    for seed in range(100):
        g = game.Game(game.shuffled(seed))
        if sorted(tuple(sorted(m)) for m in g.moves()) != sorted(moves(g.table)):
            return False
    return True


@check(1, "Finding moves")
def the_game_is_over_without_moves():
    return game.Game([1, 1, 2]).over() and not game.Game([6, 6, 6]).over()


@check(1, "Taking cards")
def the_same_card_only_once():
    return rejected([6, 1, 2], (0, 0, 0)) and rejected([4, 7, 1], (0, 1, 1)) and rejected([6, 6, 1], (0, 1, -2))


@check(1, "Taking cards")
def exactly_three_cards():
    return rejected([7, 11, 1], (0, 1)) and rejected([4, 5, 6, 3], (0, 1, 2, 3))


@check(1, "Taking cards")
def a_whole_game():
    g = game.Game([1, 7, 10, 6, 6, 6, 4, 7, 7, 2, 5, 11])
    for move in [(0, 1, 2), (0, 1, 2), (0, 1, 2), (0, 1, 2)]:
        g.take(move)
    return g.won() and len(g.taken) == 12


@check(2, "Playing well")
def wins_more_than_half():
    wins = 0
    for seed in range(300):
        g = game.Game(game.shuffled(seed))
        while not g.over():
            g.take(player.choose(g))
        wins += g.won()
    return wins > 150


@check(2, "Playing fair")
def does_not_look_into_the_deck():
    for seed in range(60):
        g = game.Game(game.shuffled(seed))
        if g.over():
            continue
        choices = set()
        for order in range(4):
            other = copy.deepcopy(g)
            random.Random(order).shuffle(other.deck)
            random.seed(1)
            choices.add(tuple(player.choose(other)))
        if len(choices) > 1:
            return False
    return True


@check(2, "Playing fair")
def does_not_change_the_game():
    g = game.Game(game.shuffled(3))
    before = copy.deepcopy(vars(g))
    move = player.choose(g)
    return tuple(sorted(move)) in moves(g.table) and vars(g) == before


@check(3, "The daily game")
def can_always_be_won():
    for n in range(1, 31):
        cards = game.daily(f"2027-04-{n:02}")
        if sorted(cards) != sorted(game.shuffled()) or not winnable(cards[:9], cards[9:], set()):
            return False
    return True


@check(3, "The daily game")
def every_day_is_different():
    return len({tuple(game.daily(f"2027-04-{n:02}")) for n in range(1, 31)}) == 30


@check(3, "The daily game")
def everyone_gets_the_same_cards():
    code = "import game; print(game.daily('2027-04-01'))"
    phones = {subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True).stdout for _ in range(3)}
    return len(phones) == 1 and phones != {""}


@check(3, "The daily game")
def is_not_given_away():
    ready = 0
    for n in range(1, 31):
        cards = game.daily(f"2027-04-{n:02}")
        ready += sum(sum(cards[i:i + 3]) == 18 for i in range(0, 33, 3))
    return ready < 80
