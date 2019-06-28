"""Estimate table turn time from party size."""
def turn_minutes(party_size):
    # bigger parties linger longer
    return 60 + party_size * 12
