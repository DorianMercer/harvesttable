"""Render a plain-text receipt for a paid order."""
from . import db


def receipt_text(conn, order_id):
    lines = ["HARVEST TABLE", "-" * 22]
    for it in db.order_items(conn, order_id):
        lines.append("%2dx %-14s %6.2f" % (it["qty"], it["name"][:14], it["price_cents"] * it["qty"] / 100))
    total = db.order_total_cents(conn, order_id)
    lines.append("-" * 22)
    lines.append("%-17s %6.2f" % ("TOTAL", total / 100))
    return "\n".join(lines)
