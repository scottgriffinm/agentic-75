import catalog


def search(query):
    """Return the ids of the products to show, best first."""
    words = query.lower().split()
    found = []
    for product in catalog.products():
        text = f"{product['name']} {product['description']}".lower()
        score = sum(text.count(word) for word in words)
        if score:
            found.append((score, product["id"]))
    found.sort(key=lambda item: item[0], reverse=True)
    return [id for score, id in found]
