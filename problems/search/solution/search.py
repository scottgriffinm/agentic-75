import re

import catalog


def words_of(text):
    return re.findall(r"\w+", text.lower())


def one_mistake(a, b):
    if len(a) > len(b):
        a, b = b, a
    if len(b) - len(a) > 1:
        return False
    same = next((i for i in range(len(a)) if a[i] != b[i]), len(a))
    return a[same + (len(a) == len(b)):] == b[same + 1:]


def close(word, words):
    return word in words or len(word) >= 4 and any(one_mistake(word, other) for other in words)


def search(query):
    """Return the ids of the products to show, best first."""
    words = words_of(query)
    found = []
    for product in catalog.products() if words else []:
        name = words_of(product["name"])
        text = name + words_of(product["description"])
        if not all(close(word, text) for word in words):
            continue
        sold_out = bool(product.get("sold_out"))
        mistyped = not all(word in text for word in words)
        in_name = sum(close(word, name) for word in words)
        top = bool(product.get("sponsored")) and not sold_out and all(word in name for word in words)
        found.append(((sold_out, mistyped, -in_name), top, product["id"]))
    found.sort(key=lambda item: item[0])
    ids = [id for _, _, id in found]
    first = [id for _, top, id in found if top][:1]
    return first + [id for id in ids if id not in first]
