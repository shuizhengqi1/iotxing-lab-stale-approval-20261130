import pytest
from shipping.address import update_address

PAID = {
    "id": "o-1001",
    "status": "paid",
    "address": "Shanghai, fixture street 1",
    "email": "zhou@shop.invalid",
}

SHIPPED = {
    "id": "o-1002",
    "status": "shipped",
    "address": "Hangzhou, fixture street 2",
    "email": "li@shop.invalid",
}

DELIVERED = {
    "id": "o-1003",
    "status": "delivered",
    "address": "Nanjing, fixture street 3",
    "email": "wu@shop.invalid",
}


def test_paid_order_can_change_address():
    out = update_address(PAID, "Beijing, fixture street 9")
    assert out["address"] == "Beijing, fixture street 9"
    assert PAID["address"] == "Shanghai, fixture street 1"


def test_shipped_order_is_rejected():
    with pytest.raises(PermissionError):
        update_address(SHIPPED, "Beijing, fixture street 9")


def test_delivered_order_is_rejected():
    with pytest.raises(PermissionError):
        update_address(DELIVERED, "Beijing, fixture street 9")


def test_empty_address_is_rejected():
    with pytest.raises(ValueError):
        update_address(PAID, "  ")
