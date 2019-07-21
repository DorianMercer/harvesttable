# API

- `api.availability(conn, venue_id)` -> tables
- `api.reservation(conn, id)` -> reservation status

Returns `(body, status)` tuples; never raises for not-found.
