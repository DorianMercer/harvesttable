"""A small JSON-style API surface over the repositories (framework-agnostic)."""
from . import db


def availability(conn, venue_id):
    return {"tables": [dict(t) for t in db.tables(conn, venue_id)]}, 200


def reservation(conn, reservation_id):
    r = db.get_reservation(conn, reservation_id)
    if not r:
        return {"error": "not found"}, 404
    return {"id": r["id"], "party_size": r["party_size"], "slot": r["slot"], "status": r["status"]}, 200
