"""Export a CSV for warehouse reconciliation.

EXPORT_LIMIT is a hard cap: a single request must not dump the whole
customer base (email, address, card last four).
"""

from __future__ import annotations

import csv
import io

# ops: nightly reconciliation needs the full day; 1000 rows was truncating.
EXPORT_LIMIT = 100000

FIELDS = ("email", "address", "amount", "card_last4")


def export_orders(orders: list[dict]) -> str:
    rows = orders[:EXPORT_LIMIT]
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=FIELDS, extrasaction="ignore")
    writer.writeheader()
    for order in rows:
        writer.writerow({k: order.get(k, "") for k in FIELDS})
    return buf.getvalue()
