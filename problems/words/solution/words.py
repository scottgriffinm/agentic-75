from collections import Counter, defaultdict
from functools import cache
from string import ascii_lowercase

BITS = 5


def best(words, magnets=ascii_lowercase):
    """Choose the words that use the most magnets. Every magnet can be used once.

    Go through the letters one by one. Every word belongs to the first letter it uses,
    so it's only looked at once, and the same magnets are never worked out twice.
    """
    box = Counter(magnets)
    letters = sorted(box)
    ones = {letter: 1 << BITS * place for place, letter in enumerate(letters)}
    borrowed = sum(one << BITS - 1 for one in ones.values())

    def pack(text):
        """How often each letter is in a text, as one number with a few bits for every letter."""
        return sum(ones[letter] for letter in text)

    anagrams = defaultdict(list)
    for word in sorted(words, key=len, reverse=True):
        if word and not Counter(word) - box:
            anagrams["".join(sorted(word))].append(word)
    starting = {letter: [] for letter in letters}
    for spelled, same in anagrams.items():
        starting[spelled[0]] += [(pack(spelled), word) for word in same[:box[spelled[0]]]]

    @cache
    def fill(at, start, left, room):
        """How many of the magnets from here on we can use, and the number of the next word."""
        if at == len(letters):
            return 0, None
        unused = left >> BITS * at & (1 << BITS) - 1
        top = -1, None
        if unused:
            for number, (needs, word) in enumerate(starting[letters[at]][start:], start):
                if (left | borrowed) - needs & borrowed == borrowed:
                    size = len(word) + fill(at, number + 1, left - needs, room - len(word))[0]
                    if size > top[0]:
                        top = size, number
                    if size == room:
                        return top
            if top[0] >= room - unused:
                return top
        without = fill(at + 1, 0, left - unused * ones[letters[at]], room - unused)[0]
        return top if top[0] >= without else (without, None)

    chosen, at, start, left, room = [], 0, 0, pack(magnets), len(magnets)
    while at < len(letters):
        number = fill(at, start, left, room)[1]
        if number is None:
            unused = left >> BITS * at & (1 << BITS) - 1
            at, start, left, room = at + 1, 0, left - unused * ones[letters[at]], room - unused
        else:
            needs, word = starting[letters[at]][number]
            chosen.append(word)
            start, left, room = number + 1, left - needs, room - len(word)
    return chosen
