"""The database that all machines share. Only what's saved here survives when a machine is switched off."""
import sqlite3

_ADDRESS = "file:updates?mode=memory&cache=shared"
_running = sqlite3.connect(_ADDRESS, uri=True, check_same_thread=False)


def connect():
    """Open an ordinary SQLite connection. Create any tables you like."""
    return sqlite3.connect(_ADDRESS, uri=True, check_same_thread=False)


def clear():
    """For tests: start again with an empty database."""
    for kind, name in _running.execute("select type, name from sqlite_master where sql is not null and name not like 'sqlite_%'").fetchall():
        _running.execute(f'drop {kind} if exists "{name}"')
    _running.commit()
