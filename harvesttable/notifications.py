"""Guest SMS/email reminders for upcoming reservations (independent of the web)."""
from . import db


def reminder_for(conn, reservation_id):
    resv = db.get_reservation(conn, reservation_id)
    guest = db.get_guest(conn, resv["guest_id"]) if resv else None
    if not resv or not guest:
        return None
    return "%s, your table for %d is booked for %s. See you soon!" % (
        guest["name"], resv["party_size"], resv["slot"])
