import stolen

RULES = [
    (lambda payment: payment["amount"] < 1000, "approve"),
    (lambda payment: stolen.is_stolen(payment["card"]), "block"),
    (lambda payment: payment["country"] != payment["home"], "review"),
    (lambda payment: payment["amount"] > 100000, "review"),
]


def decide(payment):
    """Return "approve", "review" or "block".

    payment = {
        "id": "p1",
        "card": "4000 1234 5678 9010",
        "amount": 2500,      # in cents
        "country": "NO",     # where the shop is
        "home": "NO",        # where the owner lives
        "time": 1000000,     # in seconds
    }
    """
    for matches, answer in RULES:
        if matches(payment):
            return answer
    return "approve"


def clear():
    stolen.clear()
