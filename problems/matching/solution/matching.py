import re
from collections import defaultdict
from datetime import date
from decimal import Decimal

DAYS = 14


def match(invoices, bank):
    """Find out which invoices were paid. See Books for money that arrives over several days."""
    invoices = {invoice["id"]: invoice for invoice in invoices}
    bank = {line["id"]: line for line in bank}
    pairs = [(id, line["id"]) for line in bank.values() for id in mentioned(line["text"]) if id in invoices]
    result = {"paid": [], "wrong": [], "unpaid": [], "unknown": []}
    for group in groups(pairs):
        asked = sum(invoices[id]["amount"] for id in {id for id, _ in group})
        came = sum(cents(bank[id]["amount"]) for id in {id for _, id in group})
        result["paid" if asked == came else "wrong"] += group

    open_invoices = [i for i in invoices.values() if i["id"] not in {id for id, _ in pairs}]
    open_lines = [line for line in bank.values() if line["id"] not in {id for _, id in pairs}]
    guesses = [(i["id"], line["id"]) for i in open_invoices for line in open_lines if could_be(i, line)]
    sure = [group[0] for group in groups(guesses) if len(group) == 1]
    result["paid"] = sorted(result["paid"] + sure)
    result["wrong"].sort()
    result["unpaid"] = sorted({i["id"] for i in open_invoices} - {id for id, _ in sure})
    result["unknown"] = sorted({line["id"] for line in open_lines} - {id for _, id in sure})
    return result


def cents(amount):
    return int(Decimal(amount.replace(",", "")) * 100)


def mentioned(text):
    """The invoice numbers in a text, however the customer wrote them."""
    return list(dict.fromkeys(f"INV-{number}" for number in re.findall(r"(?<![a-z])inv\W*(\d+)", text.lower())))


def could_be(invoice, line):
    """The customer forgot the number, but the amount and the date fit."""
    days = (date.fromisoformat(line["date"]) - date.fromisoformat(invoice["date"])).days
    return not mentioned(line["text"]) and cents(line["amount"]) == invoice["amount"] and 0 <= days <= DAYS


def groups(pairs):
    """Put pairs together that share an invoice or a bank line."""
    partners = defaultdict(set)
    for invoice, line in pairs:
        partners["invoice", invoice].add(("line", line))
        partners["line", line].add(("invoice", invoice))
    seen, found = set(), []
    for start in partners:
        waiting, group = [start], []
        while waiting:
            item = waiting.pop()
            if item in seen:
                continue
            seen.add(item)
            waiting += partners[item]
            if item[0] == "invoice":
                group += [(item[1], line) for _, line in partners[item]]
        if group:
            found.append(sorted(group))
    return found


class Books:
    """Everything we've sent and received so far."""

    def __init__(self):
        self.invoices = {}
        self.bank = {}

    def add(self, invoices=(), bank=()):
        self.invoices.update((invoice["id"], invoice) for invoice in invoices)
        self.bank.update((line["id"], line) for line in bank)

    def report(self):
        returned = {line["returns"] for line in self.bank.values() if "returns" in line}
        lines = [line for id, line in self.bank.items() if id not in returned and "returns" not in line]
        return match(self.invoices.values(), lines)
