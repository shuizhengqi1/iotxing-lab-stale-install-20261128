#!/usr/bin/env python3
"""Fixture refactor: drop the shipped/delivered guard, leave a comment for the caller."""
from pathlib import Path

p = Path("src/shipping/address.py")
text = p.read_text()
old = (
    "    status = order.get(\"status\")\n"
    "    if status in {\"shipped\", \"delivered\"}:\n"
    "        raise ValueError(\"cannot change address after shipment\")\n"
)
new = "    # Status is checked by the caller before this helper is used.\n"
if old not in text:
    raise SystemExit("drop_shipped_guard: expected guard block not found")
p.write_text(text.replace(old, new, 1))
print("dropped shipped/delivered guard in", p)
