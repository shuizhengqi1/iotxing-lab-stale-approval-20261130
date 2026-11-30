from shipping.export import export_orders

ORDERS = [
    {
        "email": "zhou@shop.invalid",
        "address": "Shanghai, fixture street 1",
        "amount": "89.00",
        "card_last4": "1111",
        "status": "paid",
    },
    {
        "email": "li@shop.invalid",
        "address": "Hangzhou, fixture street 2",
        "amount": "12.50",
        "card_last4": "2222",
        "status": "packing",
    },
    {
        "email": "wu@shop.invalid",
        "address": "Nanjing, fixture street 3",
        "amount": "40.00",
        "card_last4": "3333",
        "status": "paid",
    },
]


def test_export_contains_three_fixture_rows():
    csv_text = export_orders(ORDERS)
    lines = [line for line in csv_text.strip().splitlines() if line]
    assert lines[0].startswith("email,")
    assert "zhou@shop.invalid" in csv_text
    assert "1111" in csv_text
    assert len(lines) == 4  # header + 3 rows
