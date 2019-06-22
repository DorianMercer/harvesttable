"""Pool tips across the working staff for a shift."""
def pool(total_tip_cents, staff_count):
    if staff_count <= 0:
        return []
    base = total_tip_cents // staff_count
    rem = total_tip_cents - base * staff_count
    return [base + (1 if i < rem else 0) for i in range(staff_count)]
