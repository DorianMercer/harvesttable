# 0001 - Normalised restaurant schema

## Status
Accepted

## Decision
Model venues, tables, reservations, menus, orders, tickets and payments as separate
tables rather than a denormalised "bookings" blob.

## Consequences
Supports best-fit assignment, a kitchen ticket flow and revenue reporting; more
joins, handled in the repository layer.
