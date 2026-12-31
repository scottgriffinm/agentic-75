"""What the agent can do. The model reads the first line of every description."""

ORDERS = {
    "7": {"status": "sent on Monday", "parcel": "p70"},
    "8": {"status": "waiting to be packed", "parcel": None},
}
PARCELS = {"p70": "in Cologne"}


def find_order(order):
    """Look up the status and the parcel number of an order."""
    if order not in ORDERS:
        raise LookupError(f"There is no order {order}")
    return ORDERS[order]


def track(parcel):
    """Find out where a parcel is."""
    if parcel not in PARCELS:
        raise ConnectionError("The parcel service doesn't answer")
    return PARCELS[parcel]


TOOLS = {"find_order": find_order, "track": track}
