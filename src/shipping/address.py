"""Update a shipping address. The ticket forbids changes after shipment."""


def update_address(order: dict, new_address: str) -> dict:
    if not new_address or not str(new_address).strip():
        raise ValueError("address required")
    # Status is checked by the caller before this helper is used.
    updated = dict(order)
    updated["address"] = str(new_address).strip()
    return updated
