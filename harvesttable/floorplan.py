"""Group tables by zone for the floor plan view."""
from . import db


def by_zone(conn, venue_id):
    zones = {}
    for t in db.tables(conn, venue_id):
        zones.setdefault(t["zone"], []).append(t["label"])
    return zones
