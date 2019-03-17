CREATE TABLE reservations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  venue_id INTEGER NOT NULL REFERENCES venues(id),
  guest_id INTEGER NOT NULL REFERENCES guests(id),
  table_id INTEGER REFERENCES dining_tables(id),
  party_size INTEGER NOT NULL,
  slot TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'booked',
  created_at TEXT NOT NULL
);
