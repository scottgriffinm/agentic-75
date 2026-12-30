"""Today's date. Tests can change it."""
from datetime import date

_today = date(2027, 3, 10)


def today():
    return _today


def set_today(day):
    global _today
    _today = day
