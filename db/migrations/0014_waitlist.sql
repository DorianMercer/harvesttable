CREATE TABLE waitlist (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  venue_id INTEGER NOT NULL REFERENCES venues(id),
  guest_id INTEGER NOT NULL REFERENCES guests(id),
  party_size INTEGER NOT NULL,
  slot TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'waiting',
  added_at TEXT NOT NULL
);
