"""Pool tips across the working staff for a shift."""
def pool(total_tip_cents, staff_count):
    if staff_count <= 0:
        return []
    base = total_tip_cents // staff_count
    rem = total_tip_cents - base * staff_count
    return [base + (1 if i < rem else 0) for i in range(staff_count)]


def weighted_pool(total_tip_cents, weights):
    wsum = sum(weights) or 1
    raw = [total_tip_cents * w / wsum for w in weights]
    out = [int(x) for x in raw]
    rem = total_tip_cents - sum(out)
    order = sorted(range(len(raw)), key=lambda i: raw[i] - int(raw[i]), reverse=True)
    for i in range(rem):
        out[order[i]] += 1
    return out
