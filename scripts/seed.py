import os
from harvesttable import db, services

os.makedirs("instance", exist_ok=True)
conn = db.connect("instance/harvesttable.db")
venue = db.add_venue(conn, "The Harvest Table", "12 Orchard Lane")
for label, seats in [("T1", 2), ("T2", 2), ("T4", 4), ("T6", 6), ("T8", 8)]:
    db.add_table(conn, venue, label, seats)
print("seeded instance/harvesttable.db")
