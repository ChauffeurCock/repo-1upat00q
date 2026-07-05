"""Tests for the Order model."""

import pytest

from src.models.order import Order, OrderItem, OrderStatus


class TestOrderItem:
    def test_create_valid_item(self):
        item = OrderItem(product_name="Widget", quantity=2, unit_price=9.99)
        assert item.product_name == "Widget"
        assert item.quantity == 2
        assert item.unit_price == 9.99

    def test_total_price(self):
        item = OrderItem(product_name="Widget", quantity=3, unit_price=10.0)
        assert item.total_price == 30.0

    def test_invalid_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity must be at least 1"):
            OrderItem(product_name="Widget", quantity=0, unit_price=5.0)

    def test_negative_price_raises(self):
        with pytest.raises(ValueError, match="Unit price cannot be negative"):
            OrderItem(product_name="Widget", quantity=1, unit_price=-1.0)


class TestOrder:
    def _make_order(self):
        return Order(order_id="ORD-001", customer_email="test@example.com")

    def _make_item(self, name="Widget", qty=1, price=10.0):
        return OrderItem(product_name=name, quantity=qty, unit_price=price)

    def test_create_order(self):
        order = self._make_order()
        assert order.order_id == "ORD-001"
        assert order.status == OrderStatus.PENDING
        assert order.items == []

    def test_total_empty_order(self):
        order = self._make_order()
        assert order.total == 0.0

    def test_total_with_items(self):
        order = self._make_order()
        order.add_item(self._make_item("A", 2, 10.0))
        order.add_item(self._make_item("B", 1, 5.0))
        assert order.total == 25.0

    def test_item_count(self):
        order = self._make_order()
        order.add_item(self._make_item("A", 3, 10.0))
        order.add_item(self._make_item("B", 2, 5.0))
        assert order.item_count == 5

    def test_add_item(self):
        order = self._make_order()
        order.add_item(self._make_item())
        assert len(order.items) == 1

    def test_add_item_non_pending_raises(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        with pytest.raises(ValueError, match="pending orders"):
            order.add_item(self._make_item("Another"))

    def test_remove_item(self):
        order = self._make_order()
        order.add_item(self._make_item("Widget"))
        assert order.remove_item("Widget") is True
        assert len(order.items) == 0

    def test_remove_item_not_found(self):
        order = self._make_order()
        assert order.remove_item("NonExistent") is False

    def test_remove_item_non_pending_raises(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        with pytest.raises(ValueError, match="pending orders"):
            order.remove_item("Widget")

    def test_confirm_order(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        assert order.status == OrderStatus.CONFIRMED

    def test_confirm_empty_order_raises(self):
        order = self._make_order()
        with pytest.raises(ValueError, match="no items"):
            order.confirm()

    def test_confirm_non_pending_raises(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        with pytest.raises(ValueError, match="pending orders"):
            order.confirm()

    def test_ship_order(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        order.ship()
        assert order.status == OrderStatus.SHIPPED

    def test_ship_non_confirmed_raises(self):
        order = self._make_order()
        with pytest.raises(ValueError, match="confirmed orders"):
            order.ship()

    def test_deliver_order(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        order.ship()
        order.deliver()
        assert order.status == OrderStatus.DELIVERED

    def test_deliver_non_shipped_raises(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        with pytest.raises(ValueError, match="shipped orders"):
            order.deliver()

    def test_cancel_pending_order(self):
        order = self._make_order()
        order.cancel()
        assert order.status == OrderStatus.CANCELLED

    def test_cancel_confirmed_order(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        order.cancel()
        assert order.status == OrderStatus.CANCELLED

    def test_cancel_delivered_raises(self):
        order = self._make_order()
        order.add_item(self._make_item())
        order.confirm()
        order.ship()
        order.deliver()
        with pytest.raises(ValueError, match="Cannot cancel"):
            order.cancel()

    def test_cancel_already_cancelled_raises(self):
        order = self._make_order()
        order.cancel()
        with pytest.raises(ValueError, match="Cannot cancel"):
            order.cancel()

    def test_to_dict(self):
        order = self._make_order()
        order.add_item(self._make_item("Widget", 2, 15.0))
        result = order.to_dict()
        assert result["order_id"] == "ORD-001"
        assert result["customer_email"] == "test@example.com"
        assert result["total"] == 30.0
        assert result["item_count"] == 2
        assert result["status"] == "pending"
        assert len(result["items"]) == 1
        assert result["items"][0]["product_name"] == "Widget"
