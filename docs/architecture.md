# Architecture

`harvesttable.db` is the repository layer; `services` holds the rules (best-fit
table assignment with a waitlist fallback, ordering that fires kitchen tickets,
the kitchen ticket flow, and billing with tips) and depends only on `db`; `web`
and `cli` are thin. Services are unit/integration tested on in-memory SQLite.
