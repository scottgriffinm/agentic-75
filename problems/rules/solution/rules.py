import stolen

TEN_MINUTES = 600
RULES = [
    (lambda payment: payment["amount"] < 1000, "approve"),
    (lambda payment: payment["country"] != payment["home"], "review"),
    (lambda payment: payment["amount"] > 100000, "review"),
]
_seen = {}
_since = {}
_paid_back = set()


def digits(card):
    return "".join(c for c in card if c.isdigit())


def judge(payment):
    card, time = digits(payment["card"]), payment["time"]
    if stolen.is_stolen(card) or time >= _since.get(card, float("inf")):
        return "block"
    if sum(p["card"] == card and time - TEN_MINUTES <= p["time"] <= time for p in _seen.values()) >= 3:
        return "review"
    return next((answer for matches, answer in RULES if matches(payment)), "approve")


def decide(payment):
    """Return "approve", "review" or "block", and the same answer when a payment is sent again."""
    if payment["id"] not in _seen:
        _seen[payment["id"]] = {"card": digits(payment["card"]), "time": payment["time"], "answer": judge(payment)}
    return _seen[payment["id"]]["answer"]


def report(card, since):
    """Block a stolen card from this time on, and return the ids of the payments to pay back."""
    card = digits(card)
    since = _since[card] = min(since, _since.get(card, since))
    result = []
    for id, payment in sorted(_seen.items(), key=lambda item: item[1]["time"]):
        if payment["card"] != card or payment["time"] < since:
            continue
        if payment["answer"] == "review":
            payment["answer"] = "block"
        if payment["answer"] == "approve" and id not in _paid_back:
            _paid_back.add(id)
            result.append(id)
    return result


def clear():
    stolen.clear()
    _seen.clear()
    _since.clear()
    _paid_back.clear()
