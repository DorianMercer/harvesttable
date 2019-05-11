"""Operational reports."""
from . import db


def covers_by_slot(conn, venue_id):
    rows = conn.execute(
        "SELECT slot, SUM(party_size) AS covers FROM reservations WHERE venue_id = ? "
        "AND status != 'cancelled' GROUP BY slot ORDER BY slot", (venue_id,))
    return [dict(r) for r in rows]


def revenue(conn, venue_id):
    row = conn.execute(
        "SELECT COALESCE(SUM(p.amount_cents + p.tip_cents), 0) AS total FROM payments p "
        "JOIN orders o ON p.order_id = o.id WHERE o.venue_id = ?", (venue_id,)).fetchone()
    return int(row["total"])
