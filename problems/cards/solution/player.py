def choose(game):
    """Return the move the computer makes, such as (0, 3, 7).

    Very high and very low cards fit into the fewest moves, so get rid of those first.
    """
    def spread(move):
        cards = [game.table[position] for position in move]
        return max(cards) - min(cards)
    return max(game.moves(), key=spread)
