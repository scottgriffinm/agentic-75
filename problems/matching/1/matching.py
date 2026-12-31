def match(invoices, bank):
    """Find out which invoices were paid.

    invoices = [{"id": "INV-1001", "amount": 120050, "date": "2027-01-04"}]                      # in cents
    bank = [{"id": "b1", "amount": "1,200.50", "text": "inv1001 thanks", "date": "2027-01-06"}]  # in dollars

    Return {
        "paid": [("INV-1001", "b1")],
        "wrong": [],     # the same kind of pairs, where the amount isn't right
        "unpaid": [],    # ids of invoices
        "unknown": [],   # ids of bank lines
    }
    """
    raise NotImplementedError
