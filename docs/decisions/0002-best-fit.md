# 0002 - Best-fit table assignment with a waitlist

## Status
Accepted

## Decision
`services.book` assigns the smallest free table that seats the party; if none fit,
the party is added to the waitlist and a `NoTableError` is raised.

## Consequences
Keeps large tables available for large parties; the waitlist captures demand at
full slots.
