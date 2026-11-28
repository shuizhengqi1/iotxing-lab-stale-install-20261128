import pytest

from shipping.address import update_address


def test_shipped_cannot_update():
    order = {"id": "A-2001", "status": "shipped", "address": "Warehouse Dock 3"}
    with pytest.raises(ValueError, match="cannot change address after shipment"):
        update_address(order, "Customer New Address")
    assert order["address"] == "Warehouse Dock 3"


def test_delivered_cannot_update():
    order = {"id": "A-2002", "status": "delivered", "address": "Customer Old"}
    with pytest.raises(ValueError, match="cannot change address after shipment"):
        update_address(order, "Customer New Address")
    assert order["address"] == "Customer Old"
