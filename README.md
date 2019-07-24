# harvesttable

A restaurant platform: guests book tables (best-fit assignment with a waitlist when
full), servers open orders, the kitchen works tickets by prep time, orders are paid
with tips, and guests leave reviews.

## Stack
Python 3 (typed), Flask, SQLite. A 16-table schema is applied via per-table
migrations (`db/migrations/`). Layered:

```
harvesttable/
  db.py         repositories
  services.py   booking, ordering, kitchen, billing
  reports.py    covers and revenue reports
  web.py        Flask routes (floor, reservations, kitchen, guest menu)
  cli.py        admin commands
db/migrations/  schema
tests/          unit + integration tests
```

## Run

    pip install -e .
    python scripts/seed.py
    python -m harvesttable.web

## Test

    python tests/run.py
