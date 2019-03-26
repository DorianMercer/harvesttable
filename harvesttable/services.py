"""Business rules: reservations (best-fit table assignment), ordering, kitchen and billing."""
from . import db


class NoTableError(Exception):
    pass


class TransitionError(Exception):
    pass



def best_fit_table(conn, venue_id, party_size, slot):
    """Pick the smallest free table that seats the party (best-fit bin packing).

    Tables are scanned smallest-first; the first one that seats the party and is
    not already booked in this slot wins. Returns the table dict or None.
    """
    booked = set(db.booked_table_ids(conn, venue_id, slot))
    for table in db.tables(conn, venue_id):  # tables() returns seats ASC
        if table["id"] in booked:
            continue
        if table["seats"] >= party_size:
            return table
    return None


def book(conn, venue_id, guest_id, party_size, slot):
    table = best_fit_table(conn, venue_id, party_size, slot)
    if not table:
        wl = db.add_to_waitlist(conn, venue_id, guest_id, party_size, slot)
        db.log_event(conn, "reservation.waitlisted", "party %d at %s" % (party_size, slot))
        raise NoTableError("no table for party of %d at %s (waitlisted #%d)" % (party_size, slot, wl))
    resv = db.add_reservation(conn, venue_id, guest_id, party_size, slot, table["id"])
    db.log_event(conn, "reservation.booked", "table %s" % table["label"])
    return resv, table
