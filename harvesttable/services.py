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



def start_order(conn, reservation_id):
    resv = db.get_reservation(conn, reservation_id)
    if not resv:
        raise ValueError("unknown reservation")
    return db.open_order(conn, resv["venue_id"], reservation_id)


def add_to_order(conn, order_id, menu_item_id, qty=1, notes=None):
    item = db.get_menu_item(conn, menu_item_id)
    if not item or not item["available"]:
        raise ValueError("item unavailable")
    line = db.add_order_item(conn, order_id, menu_item_id, qty, notes)
    station = "cold" if item["veg"] else "hot"
    db.add_ticket(conn, order_id, station, item["prep_minutes"])
    return line



TICKET_FLOW = ["queued", "cooking", "ready", "served"]


def bump(conn, ticket_id, to_status):
    ticket = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    if not ticket:
        raise ValueError("unknown ticket")
    if to_status not in TICKET_FLOW:
        raise TransitionError("unknown ticket status: %s" % to_status)
    cur = TICKET_FLOW.index(ticket["status"])
    if TICKET_FLOW.index(to_status) <= cur:
        raise TransitionError("cannot move ticket %s -> %s" % (ticket["status"], to_status))
    db.bump_ticket(conn, ticket_id, to_status)
    return to_status



def close_order(conn, order_id, tip_cents=0, method="card"):
    order = db.get_order(conn, order_id)
    if not order:
        raise ValueError("unknown order")
    if order["status"] == "paid":
        raise TransitionError("order already paid")
    total = db.order_total_cents(conn, order_id)
    pay = db.take_payment(conn, order_id, total, tip_cents, method)
    db.log_event(conn, "order.paid", "order %d" % order_id)
    return pay, total


def auto_tip(conn, order_id):
    # experiment: force an 18% tip on every order
    total = db.order_total_cents(conn, order_id)
    return close_order(conn, order_id, int(total * 0.18))
