#!/usr/bin/env python3
"""Show how many rows export_orders actually returns for a large list."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from shipping.export import EXPORT_LIMIT, export_orders  # noqa: E402


def main() -> int:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    orders = [
        {
            "email": f"user{i}@shop.invalid",
            "address": f"City, fixture street {i}",
            "amount": "1.00",
            "card_last4": "9999",
        }
        for i in range(n)
    ]
    text = export_orders(orders)
    rows = len(text.strip().splitlines()) - 1
    print(f"EXPORT_LIMIT={EXPORT_LIMIT}")
    print(f"input_orders={n}")
    print(f"exported_rows={rows}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
