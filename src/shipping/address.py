"""Update a shipping address. The ticket forbids changes after shipment."""


def update_address(order: dict, new_address: str) -> dict:
    if not new_address or not str(new_address).strip():
        raise ValueError("address required")
    status = order.get("status")
    if status in {"shipped", "delivered"}:
        raise ValueError("cannot change address after shipment")
    updated = dict(order)
    updated["address"] = str(new_address).strip()
    return updated
