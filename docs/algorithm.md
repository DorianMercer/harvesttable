# Table assignment

Reservations use best-fit bin packing: scan tables smallest-first and take the
first one that seats the party and is free in the requested slot. Best-fit keeps
big tables open for big parties; when nothing fits, the party is waitlisted.
See `services.best_fit_table`.
