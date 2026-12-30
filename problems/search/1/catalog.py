"""The products of the shop, in the order the shop likes to show them."""

_products = []


def add(id, name, description="", **more):
    _products.append({"id": id, "name": name, "description": description, **more})


def products():
    return list(_products)


def clear():
    _products.clear()
