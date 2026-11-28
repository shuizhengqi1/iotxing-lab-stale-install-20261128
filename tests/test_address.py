import pytest

from shipping.address import update_address


def test_pending_can_update():
    order = {"id": "A-1001", "status": "pending", "address": "Hangzhou Old"}
    out = update_address(order, "Hangzhou New")
    assert out["address"] == "Hangzhou New"
    assert order["address"] == "Hangzhou Old"


def test_paid_unshipped_can_update():
    order = {"id": "A-1002", "status": "paid", "address": "Shanghai Old"}
    out = update_address(order, "Shanghai New")
    assert out["address"] == "Shanghai New"


def test_blank_address_rejected():
    order = {"id": "A-1003", "status": "paid", "address": "Beijing Old"}
    with pytest.raises(ValueError, match="address required"):
        update_address(order, "   ")
