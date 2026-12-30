import clock
import weather

MINUTE, HOUR, DAY = 60, 3600, 86400
LIMIT = 100
_saved = {}
_quiet_until = 0


def forecast(city):
    """Return the forecast the app shows for a city."""
    global _quiet_until
    key, now = city.strip().lower(), clock.now()
    entry = _saved.get(key)
    looks = entry[2] + 1 if entry else 1
    if entry:
        del _saved[key]
        entry = _saved[key] = (*entry[:2], looks)
        if now - entry[1] <= HOUR:
            return dict(entry[0])
    try:
        if now < _quiet_until:
            raise weather.Unavailable()
        report = weather.fetch(city.strip())
    except weather.Unavailable:
        if now >= _quiet_until:
            _quiet_until = now + MINUTE
        if entry and now - entry[1] <= DAY:
            return {**entry[0], "old": True}
        raise
    if key not in _saved and len(_saved) == LIMIT:
        del _saved[next((c for c in _saved if _saved[c][2] == 1), next(iter(_saved)))]
    _saved[key] = (report, now, looks)
    return dict(report)


def clear():
    global _quiet_until
    _saved.clear()
    _quiet_until = 0
