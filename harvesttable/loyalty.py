"""Simple guest loyalty tiers from lifetime spend (cents)."""
def tier(spend_cents):
    if spend_cents >= 100000:
        return "gold"
    if spend_cents >= 30000:
        return "silver"
    return "bronze"


def points(spend_cents):
    return spend_cents // 100
