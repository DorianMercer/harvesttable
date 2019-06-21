"""Track ingredient stock and flag items that should be 86'd (sold out)."""
_stock = {}


def set_stock(name, qty):
    _stock[name] = qty


def consume(name, qty):
    _stock[name] = max(0, _stock.get(name, 0) - qty)
    return _stock[name]


def eighty_sixed():
    return [name for name, qty in _stock.items() if qty <= 0]
