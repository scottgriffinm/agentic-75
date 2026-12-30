from decimal import ROUND_HALF_UP, Decimal


def balances(expenses):
    """Return what each person gets back in euro cents. A negative balance is owed."""
    result = {}
    for expense in expenses:
        exact = expense["amount"] * Decimal(expense.get("rate", "1"))
        amount = int(exact.quantize(Decimal(1), ROUND_HALF_UP))
        share, extra = divmod(amount, len(expense["for"]))
        result[expense["paid_by"]] = result.get(expense["paid_by"], 0) + amount
        for place, person in enumerate(expense["for"]):
            result[person] = result.get(person, 0) - share - (place < extra)
    return result


def settle(expenses):
    """Return payments such as ("ben", "ana", 333) that bring every balance to zero."""
    left = balances(expenses)
    owed = [person for person in left if left[person] > 0]
    payments = []
    for person in left:
        while left[person] < 0:
            to = owed[-1]
            amount = min(-left[person], left[to])
            payments.append((person, to, amount))
            left[person] += amount
            left[to] -= amount
            if not left[to]:
                owed.pop()
    return payments
