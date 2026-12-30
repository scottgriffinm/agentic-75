import json
from contextlib import closing

import clock
import database
import shops

MINUTE, DAY = 60, 24 * 3600
LONGEST_SEND = 5 * MINUTE

TABLES = """
create table if not exists updates (number integer primary key, shop text, body text, accepted real);
create index if not exists by_shop on updates (shop, number);
create table if not exists turns (shop text primary key, next real);
create index if not exists by_turn on turns (next);
"""


def connect():
    db = database.connect()
    db.executescript(TABLES)
    return closing(db)


def accept(update):
    """Save an update from the website, to be sent by work()."""
    with connect() as db, db:
        db.execute("insert into updates (shop, body, accepted) values (?, ?, ?)", (update["shop"], json.dumps(update), clock.now()))
        db.execute("insert or ignore into turns values (?, 0)", (update["shop"],))


def work():
    """Send the oldest update of the shop that has waited longest for its turn."""
    job = claim()
    if job is None:
        return
    number, shop, body = job
    try:
        shops.send(shop, json.loads(body))
    except shops.Down:
        next_turn(shop, clock.now() + MINUTE)
    else:
        next_turn(shop, clock.now(), sent=number)


def claim():
    """Take a shop's turn, so no other machine sends to it. If this machine dies, the turn comes back."""
    with connect() as db, db:
        db.execute("begin immediate")
        db.execute("delete from updates where accepted < ?", (clock.now() - DAY,))
        job = db.execute(
            "select number, shop, body from turns join updates using (shop) where next <= ? order by next, number limit 1",
            (clock.now(),),
        ).fetchone()
        if job:
            db.execute("update turns set next = ? where shop = ?", (clock.now() + LONGEST_SEND, job[1]))
        return job


def next_turn(shop, when, sent=None):
    with connect() as db, db:
        db.execute("delete from updates where number = ?", (sent,))
        db.execute("update turns set next = ? where shop = ?", (when, shop))
