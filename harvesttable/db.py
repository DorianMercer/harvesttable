"""Data access (repositories) over the migration-defined schema."""
import datetime
import os
import sqlite3
from typing import Dict, List, Optional


def _migrations_dir() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "db", "migrations"), os.path.join(here, "..", "db", "migrations")):
        if os.path.isdir(cand):
            return cand
    return os.path.join(here, "db", "migrations")


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    mdir = _migrations_dir()
    for name in sorted(os.listdir(mdir)):
        if name.endswith(".sql"):
            with open(os.path.join(mdir, name)) as fh:
                conn.executescript(fh.read())
    conn.commit()
    return conn


def _now() -> str:
    return datetime.datetime.now().replace(microsecond=0).isoformat()



def add_venue(conn, name, address=None, opens="11:00", closes="23:00") -> int:
    cur = conn.execute(
        "INSERT INTO venues (name, address, opens, closes, created_at) VALUES (?, ?, ?, ?, ?)",
        (name, address, opens, closes, _now()))
    conn.commit()
    return cur.lastrowid


def get_venue(conn, venue_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM venues WHERE id = ?", (venue_id,)).fetchone()
    return dict(row) if row else None



def add_table(conn, venue_id, label, seats, zone="main") -> int:
    cur = conn.execute(
        "INSERT INTO dining_tables (venue_id, label, seats, zone) VALUES (?, ?, ?, ?)",
        (venue_id, label, seats, zone))
    conn.commit()
    return cur.lastrowid


def get_table(conn, table_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM dining_tables WHERE id = ?", (table_id,)).fetchone()
    return dict(row) if row else None


def tables(conn, venue_id) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM dining_tables WHERE venue_id = ? ORDER BY seats", (venue_id,))]



def add_guest(conn, name, email=None, phone=None, vip=0) -> int:
    cur = conn.execute(
        "INSERT INTO guests (name, email, phone, vip, created_at) VALUES (?, ?, ?, ?, ?)",
        (name, email, phone, vip, _now()))
    conn.commit()
    return cur.lastrowid


def get_guest(conn, guest_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM guests WHERE id = ?", (guest_id,)).fetchone()
    return dict(row) if row else None



def add_reservation(conn, venue_id, guest_id, party_size, slot, table_id=None) -> int:
    cur = conn.execute(
        "INSERT INTO reservations (venue_id, guest_id, table_id, party_size, slot, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?)", (venue_id, guest_id, table_id, party_size, slot, _now()))
    conn.commit()
    return cur.lastrowid


def get_reservation(conn, reservation_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM reservations WHERE id = ?", (reservation_id,)).fetchone()
    return dict(row) if row else None


def reservations_in_slot(conn, venue_id, slot) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM reservations WHERE venue_id = ? AND slot = ? AND status != 'cancelled'",
        (venue_id, slot))]


def booked_table_ids(conn, venue_id, slot) -> List[int]:
    rows = conn.execute(
        "SELECT table_id FROM reservations WHERE venue_id = ? AND slot = ? AND table_id IS NOT NULL "
        "AND status != 'cancelled'", (venue_id, slot))
    return [r["table_id"] for r in rows]


def set_reservation_status(conn, reservation_id, status) -> None:
    conn.execute("UPDATE reservations SET status = ? WHERE id = ?", (status, reservation_id))
    conn.commit()



def add_to_waitlist(conn, venue_id, guest_id, party_size, slot) -> int:
    cur = conn.execute(
        "INSERT INTO waitlist (venue_id, guest_id, party_size, slot, added_at) VALUES (?, ?, ?, ?, ?)",
        (venue_id, guest_id, party_size, slot, _now()))
    conn.commit()
    return cur.lastrowid


def waitlist(conn, venue_id) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM waitlist WHERE venue_id = ? AND status = 'waiting' ORDER BY added_at",
        (venue_id,))]



def log_event(conn, kind, detail="") -> None:
    conn.execute("INSERT INTO events (kind, detail, at) VALUES (?, ?, ?)", (kind, detail, _now()))
    conn.commit()



def add_category(conn, venue_id, name, sort=0) -> int:
    cur = conn.execute("INSERT INTO menu_categories (venue_id, name, sort) VALUES (?, ?, ?)",
                       (venue_id, name, sort))
    conn.commit()
    return cur.lastrowid


def add_menu_item(conn, category_id, name, price_cents, prep_minutes=10, veg=0) -> int:
    cur = conn.execute(
        "INSERT INTO menu_items (category_id, name, price_cents, prep_minutes, veg) VALUES (?, ?, ?, ?, ?)",
        (category_id, name, price_cents, prep_minutes, veg))
    conn.commit()
    return cur.lastrowid


def get_menu_item(conn, item_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM menu_items WHERE id = ?", (item_id,)).fetchone()
    return dict(row) if row else None


def menu(conn, venue_id) -> List[Dict]:
    rows = conn.execute(
        "SELECT mi.*, mc.name AS category FROM menu_items mi "
        "JOIN menu_categories mc ON mi.category_id = mc.id WHERE mc.venue_id = ? "
        "ORDER BY mc.sort, mi.name", (venue_id,))
    return [dict(r) for r in rows]



def open_order(conn, venue_id, reservation_id=None) -> int:
    cur = conn.execute(
        "INSERT INTO orders (reservation_id, venue_id, opened_at) VALUES (?, ?, ?)",
        (reservation_id, venue_id, _now()))
    conn.commit()
    return cur.lastrowid


def get_order(conn, order_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    return dict(row) if row else None


def add_order_item(conn, order_id, menu_item_id, qty=1, notes=None) -> int:
    cur = conn.execute(
        "INSERT INTO order_items (order_id, menu_item_id, qty, notes) VALUES (?, ?, ?, ?)",
        (order_id, menu_item_id, qty, notes))
    conn.commit()
    return cur.lastrowid


def order_items(conn, order_id) -> List[Dict]:
    rows = conn.execute(
        "SELECT oi.*, mi.name, mi.price_cents, mi.prep_minutes FROM order_items oi "
        "JOIN menu_items mi ON oi.menu_item_id = mi.id WHERE oi.order_id = ?", (order_id,))
    return [dict(r) for r in rows]


def order_total_cents(conn, order_id) -> int:
    row = conn.execute(
        "SELECT COALESCE(SUM(mi.price_cents * oi.qty), 0) AS total FROM order_items oi "
        "JOIN menu_items mi ON oi.menu_item_id = mi.id WHERE oi.order_id = ?", (order_id,)).fetchone()
    return int(row["total"])


def set_order_status(conn, order_id, status) -> None:
    conn.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    conn.commit()



def add_ticket(conn, order_id, station, prep_minutes) -> int:
    cur = conn.execute(
        "INSERT INTO tickets (order_id, station, prep_minutes, at) VALUES (?, ?, ?, ?)",
        (order_id, station, prep_minutes, _now()))
    conn.commit()
    return cur.lastrowid


def queued_tickets(conn) -> List[Dict]:
    return [dict(r) for r in conn.execute(
        "SELECT * FROM tickets WHERE status = 'queued' ORDER BY prep_minutes DESC, id")]


def bump_ticket(conn, ticket_id, status) -> None:
    conn.execute("UPDATE tickets SET status = ? WHERE id = ?", (status, ticket_id))
    conn.commit()



def take_payment(conn, order_id, amount_cents, tip_cents=0, method="card") -> int:
    cur = conn.execute(
        "INSERT INTO payments (order_id, amount_cents, tip_cents, method, at) VALUES (?, ?, ?, ?, ?)",
        (order_id, amount_cents, tip_cents, method, _now()))
    conn.execute("UPDATE orders SET status = 'paid' WHERE id = ?", (order_id,))
    conn.commit()
    return cur.lastrowid


def order_payment(conn, order_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM payments WHERE order_id = ?", (order_id,)).fetchone()
    return dict(row) if row else None



def add_review(conn, reservation_id, rating, comment=None) -> int:
    cur = conn.execute(
        "INSERT INTO reviews (reservation_id, rating, comment, at) VALUES (?, ?, ?, ?)",
        (reservation_id, rating, comment, _now()))
    conn.commit()
    return cur.lastrowid


def average_rating(conn, venue_id) -> float:
    row = conn.execute(
        "SELECT AVG(rv.rating) AS avg FROM reviews rv JOIN reservations r ON rv.reservation_id = r.id "
        "WHERE r.venue_id = ?", (venue_id,)).fetchone()
    return round(row["avg"], 2) if row["avg"] is not None else 0.0



def add_staff(conn, venue_id, name, role="server") -> int:
    cur = conn.execute("INSERT INTO staff (venue_id, name, role) VALUES (?, ?, ?)",
                       (venue_id, name, role))
    conn.commit()
    return cur.lastrowid


def add_shift(conn, staff_id, day, starts, ends) -> int:
    cur = conn.execute("INSERT INTO shifts (staff_id, day, starts, ends) VALUES (?, ?, ?, ?)",
                       (staff_id, day, starts, ends))
    conn.commit()
    return cur.lastrowid



def stats(conn, venue_id) -> Dict:
    def one(sql, params):
        return conn.execute(sql, params).fetchone()[0]
    return {
        "reservations": one("SELECT COUNT(*) FROM reservations WHERE venue_id = ?", (venue_id,)),
        "covers": one("SELECT COALESCE(SUM(party_size),0) FROM reservations WHERE venue_id = ? AND status != 'cancelled'", (venue_id,)),
        "open_orders": one("SELECT COUNT(*) FROM orders WHERE venue_id = ? AND status = 'open'", (venue_id,)),
        "waiting": one("SELECT COUNT(*) FROM waitlist WHERE venue_id = ? AND status = 'waiting'", (venue_id,)),
    }
