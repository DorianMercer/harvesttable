"""Menu pricing helpers: tax and service charge."""
TAX_RATE = 0.08
SERVICE_RATE = 0.125


def with_tax(subtotal_cents):
    return int(round(subtotal_cents * (1 + TAX_RATE)))


def suggested_service(subtotal_cents):
    return int(round(subtotal_cents * SERVICE_RATE))
