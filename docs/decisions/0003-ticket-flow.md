# 0003 - Kitchen ticket flow by prep time

## Status
Accepted

## Decision
Order items fire kitchen tickets routed to a station (hot/cold) carrying the item's
prep time; the queue is worked longest-prep-first so plates finish together.

## Consequences
Courses arrive coordinated; the flow is `queued -> cooking -> ready -> served` and
moves forward only.
