"""Tests for the Product model."""

import pytest

from src.models.product import Product


class TestProduct:
    def _make_product(self, **kwargs):
        defaults = {"name": "Widget", "price": 19.99, "sku": "WDG-001", "quantity": 10}
        defaults.update(kwargs)
        return Product(**defaults)

    def test_create_valid_product(self):
        p = self._make_product()
        assert p.name == "Widget"
        assert p.price == 19.99
        assert p.sku == "WDG-001"

    def test_negative_price_raises(self):
        with pytest.raises(ValueError, match="Price cannot be negative"):
            self._make_product(price=-1)

    def test_negative_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity cannot be negative"):
            self._make_product(quantity=-1)

    def test_is_in_stock_true(self):
        p = self._make_product(quantity=5, is_available=True)
        assert p.is_in_stock is True

    def test_is_in_stock_no_quantity(self):
        p = self._make_product(quantity=0)
        assert p.is_in_stock is False

    def test_is_in_stock_unavailable(self):
        p = self._make_product(quantity=5, is_available=False)
        assert p.is_in_stock is False

    def test_apply_discount(self):
        p = self._make_product(price=100.0)
        new_price = p.apply_discount(20)
        assert new_price == 80.0
        assert p.price == 80.0

    def test_apply_discount_zero(self):
        p = self._make_product(price=50.0)
        new_price = p.apply_discount(0)
        assert new_price == 50.0

    def test_apply_discount_invalid_raises(self):
        p = self._make_product()
        with pytest.raises(ValueError, match="between 0 and 100"):
            p.apply_discount(101)
        with pytest.raises(ValueError, match="between 0 and 100"):
            p.apply_discount(-5)

    def test_restock(self):
        p = self._make_product(quantity=5)
        p.restock(10)
        assert p.quantity == 15

    def test_restock_negative_raises(self):
        p = self._make_product()
        with pytest.raises(ValueError, match="cannot be negative"):
            p.restock(-1)

    def test_sell_success(self):
        p = self._make_product(quantity=5)
        assert p.sell(3) is True
        assert p.quantity == 2

    def test_sell_insufficient_stock(self):
        p = self._make_product(quantity=2)
        assert p.sell(5) is False
        assert p.quantity == 2

    def test_sell_invalid_amount_raises(self):
        p = self._make_product()
        with pytest.raises(ValueError, match="at least 1"):
            p.sell(0)

    def test_to_dict(self):
        p = self._make_product()
        result = p.to_dict()
        assert result["name"] == "Widget"
        assert result["price"] == 19.99
        assert result["sku"] == "WDG-001"
        assert result["is_in_stock"] is True
