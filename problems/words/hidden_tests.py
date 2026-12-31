import random
from collections import Counter
from itertools import combinations
from string import ascii_lowercase


def fits(chosen, words, magnets=ascii_lowercase):
    return not Counter(chosen) - Counter(words) and not Counter("".join(chosen)) - Counter(magnets)


def size(words, magnets=None):
    chosen = module.best(list(words)) if magnets is None else module.best(list(words), magnets)
    return len("".join(chosen)) if fits(chosen, words, magnets or ascii_lowercase) else -1


def most(words, magnets=ascii_lowercase):
    sizes = [0]
    for n in range(1, len(words) + 1):
        sizes += [len("".join(c)) for c in combinations(words, n) if fits(c, words, magnets)]
    return max(sizes)


def some_words(seed, count, letters, longest=6):
    pick = random.Random(seed)
    return ["".join(pick.choice(letters) for _ in range(pick.randint(2, longest))) for _ in range(count)]


@check(1, "The most letters")
def short_words_can_win():
    return size(["planet", "plum", "tease", "tan", "dogs", "peck"]) == most(["planet", "plum", "tease", "tan", "dogs", "peck"])


@check(1, "The most letters")
def one_long_word_is_not_always_best():
    return size(["abcdef", "abcx", "defy"]) == 8


@check(1, "The most letters")
def best_of_every_choice():
    return all(size(some_words(n, 9, "abcdefghij")) == most(some_words(n, 9, "abcdefghij")) for n in range(40))


@check(1, "One magnet of every letter")
def words_with_a_double_letter():
    return module.best(["coffee"]) == [] and size(["coffee", "tea"]) == 3


@check(1, "One magnet of every letter")
def nothing_to_choose_from():
    return module.best([]) == []


@check(2, "Long menus")
def three_thousand_words():
    words = some_words(1, 3000, "abcdefghijklmn")
    return size(words) == 14


@check(2, "Long menus")
def a_menu_where_nothing_fits_perfectly():
    words = ["a" + word for word in some_words(2, 3000, "bcdefghijklm", 5)] + ["no"]
    longest = max(len(word) for word in words if len(set(word)) == len(word))
    return size(words) == longest + 2


@check(2, "Long menus")
def long_words_that_get_in_the_way():
    pick = random.Random(3)
    words = ["afk" + "".join(pick.sample("bcdeghijlmn", 5)) for _ in range(3000)]
    return size(words + ["abcde", "fghij", "klmn"]) == 14


@check(2, "Long menus")
def the_same_letters_again_and_again():
    words = ["".join(random.Random(n).sample("abcdefg", 5)) for n in range(3000)] + ["hij"]
    return size(words) == 8


@check(3, "More magnets")
def double_letters_are_fine_now():
    return module.best(["coffee"], "coffee") == ["coffee"] and module.best(["coffee"], "cofe") == []


@check(3, "More magnets")
def best_of_every_choice_with_more_magnets():
    for n in range(40):
        words, magnets = some_words(n, 8, "abcdef"), "".join(random.Random(n).choices("abcdef", k=12))
        if size(words, magnets) != most(words, magnets):
            return False
    return True


@check(3, "More magnets")
def the_same_word_twice():
    return sorted(module.best(["tea", "tea"], "teatea")) == ["tea", "tea"] and module.best(["tea"], "teatea") == ["tea"]


@check(3, "More magnets")
def still_works_without_a_box():
    return size(["tea", "coffee", "pud"]) == 6


def setup():
    global module
    module = words
