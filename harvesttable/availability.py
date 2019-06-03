"""Slot availability across the evening for a venue."""
from . import db

SLOTS = ["17:30", "18:00", "18:30", "19:00", "19:30", "20:00", "20:30", "21:00"]


def open_slots(conn, venue_id, party_size, day):
    out = []
    for hhmm in SLOTS:
        slot = day + "T" + hhmm
        booked = set(db.booked_table_ids(conn, venue_id, slot))
        if any(t["seats"] >= party_size and t["id"] not in booked for t in db.tables(conn, venue_id)):
            out.append(hhmm)
    return out


def next_open(conn, venue_id, party_size, day):
    slots = open_slots(conn, venue_id, party_size, day)
    return slots[0] if slots else None
