from harvesttable import db, services


def check(c, m):
    if not c:
        raise SystemExit("FAIL: " + m)


conn = db.connect()
venue = db.add_venue(conn, "The Harvest Table")
guest = db.add_guest(conn, "Dana Lane", "dana@guest.test")
t2 = db.add_table(conn, venue, "T2", 2)
t4 = db.add_table(conn, venue, "T4", 4)
t6 = db.add_table(conn, venue, "T6", 6)

resv, table = services.book(conn, venue, guest, 3, "2019-06-01T19:00")
check(table["label"] == "T4", "best-fit picks the smallest table that seats the party")
g2 = db.add_guest(conn, "Sam Reed")
resv2, table2 = services.book(conn, venue, g2, 4, "2019-06-01T19:00")
check(table2["label"] == "T6", "next party of 4 takes the free 6-top")
check(len(db.reservations_in_slot(conn, venue, "2019-06-01T19:00")) == 2, "two reservations booked")

g3 = db.add_guest(conn, "Pat Vale")
try:
    services.book(conn, venue, g3, 5, "2019-06-01T19:00")
    check(False, "no free table seats 5 -> should waitlist")
except services.NoTableError:
    pass
check(len(db.waitlist(conn, venue)) == 1, "party added to the waitlist")

cat = db.add_category(conn, venue, "Mains", 1)
soup = db.add_menu_item(conn, cat, "Pumpkin soup", 900, prep_minutes=8, veg=1)
steak = db.add_menu_item(conn, cat, "Ribeye steak", 2800, prep_minutes=20)
check(len(db.menu(conn, venue)) == 2, "menu lists items")

order = services.start_order(conn, resv)
services.add_to_order(conn, order, soup, qty=2)
services.add_to_order(conn, order, steak, qty=1)
check(db.order_total_cents(conn, order) == 900 * 2 + 2800, "order total sums line items")
check(len(db.queued_tickets(conn)) == 2, "kitchen tickets queued")
check(db.queued_tickets(conn)[0]["prep_minutes"] == 20, "longest prep ticket first")

tk = db.queued_tickets(conn)[0]["id"]
services.bump(conn, tk, "cooking")
services.bump(conn, tk, "ready")
try:
    services.bump(conn, tk, "queued")
    check(False, "ticket cannot move backwards")
except services.TransitionError:
    pass

pay, total = services.close_order(conn, order, tip_cents=500)
check(total == 900 * 2 + 2800, "billed total")
check(db.get_order(conn, order)["status"] == "paid", "order marked paid")
check(db.order_payment(conn, order)["tip_cents"] == 500, "tip recorded")

db.add_review(conn, resv, 5, "Lovely meal")
check(db.average_rating(conn, venue) == 5.0, "average rating")
st = db.stats(conn, venue)
check(st["reservations"] >= 1, "stats reservations")

print("all tests passed")
