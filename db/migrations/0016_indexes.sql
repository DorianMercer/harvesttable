CREATE INDEX idx_resv_slot ON reservations(venue_id, slot);
CREATE INDEX idx_order_status ON orders(status);
CREATE INDEX idx_ticket_status ON tickets(status);
