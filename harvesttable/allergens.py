"""Allergen tagging and a guest-safe filter over the menu."""
KNOWN = ("gluten", "dairy", "nuts", "shellfish", "egg", "soy")


def safe_for(items, avoid):
    avoid = set(avoid)
    return [it for it in items if not (set(it.get("allergens", [])) & avoid)]
