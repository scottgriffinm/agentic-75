import weather

_saved = {}


def forecast(city):
    """Return the forecast the app shows for a city."""
    if city not in _saved:
        _saved[city] = weather.fetch(city)
    return dict(_saved[city])


def clear():
    _saved.clear()
