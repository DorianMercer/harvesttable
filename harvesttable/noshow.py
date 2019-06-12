"""No-show policy: decide a hold/penalty from party size and lead time."""
def penalty_cents(party_size, hours_notice):
    if hours_notice >= 24:
        return 0
    return party_size * 1000
