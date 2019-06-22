"""Time-based happy-hour discounts on selected items."""
HAPPY_FROM, HAPPY_TO = "16:00", "18:00"


def is_happy_hour(hhmm):
    return HAPPY_FROM <= hhmm < HAPPY_TO


def discounted(price_cents, hhmm, percent=20):
    if is_happy_hour(hhmm):
        return int(round(price_cents * (100 - percent) / 100))
    return price_cents
