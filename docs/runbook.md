# Runbook

## A full slot
`services.book` waitlists parties when no table fits. Clear the waitlist as tables
free up (cancellations / paid orders) by re-running `book` for waiting parties.

## Kitchen backed up
Watch `db.queued_tickets`; `prep.ready_in_minutes` estimates clear time from queue
depth and station capacity. Re-route cold-station items if the hot line is deep.
