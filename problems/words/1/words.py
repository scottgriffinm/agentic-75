def best(words):
    """Choose the words that use the most magnets. There's one magnet of every letter."""
    chosen, used = [], set()
    for word in sorted(words, key=len, reverse=True):
        if not used & set(word):
            chosen.append(word)
            used |= set(word)
    return chosen
