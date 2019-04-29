CREATE TABLE reviews (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  reservation_id INTEGER NOT NULL REFERENCES reservations(id),
  rating INTEGER NOT NULL,
  comment TEXT,
  at TEXT NOT NULL
);
