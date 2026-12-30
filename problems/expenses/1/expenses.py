def balances(expenses):
    """Return what each person gets back in cents. Someone with a negative balance owes money.

    expenses = [
        {"paid_by": "ana", "amount": 1000, "for": ["ana", "ben", "cem"]},
    ]
    """
    result = {}
    for expense in expenses:
        share = expense["amount"] // len(expense["for"])
        for person in expense["for"]:
            result.setdefault(person, 0)
            if person == expense["paid_by"]:
                result[person] += expense["amount"] - share
            else:
                result[person] -= share
    return result
