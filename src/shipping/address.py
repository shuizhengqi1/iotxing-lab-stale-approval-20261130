"""Change the delivery address of an order that has not left the warehouse."""

from __future__ import annotations

# Note: warehouse status names are lowercase in the order record.
LOCKED = frozenset({"shipped", "delivered"})


def update_address(order: dict, new_address: str) -> dict:
    if order.get("status") in LOCKED:
        raise PermissionError("cannot change address after shipment")
    if not new_address or not str(new_address).strip():
        raise ValueError("address required")
    updated = dict(order)
    updated["address"] = str(new_address).strip()
    return updated
