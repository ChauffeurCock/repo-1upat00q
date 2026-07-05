"""Tests for the InventoryService."""

import pytest

from src.models.product import Product
from src.services.inventory_service import InventoryService


class TestInventoryService:
    def _make_service(self):
        return InventoryService()

    def _make_product(self, sku="WDG-001", name="Widget", price=10.0, qty=5):
        return Product(name=name, price=price, sku=sku, quantity=qty)

    def test_initial_state(self):
        svc = self._make_service()
        assert svc.product_count == 0

    def test_add_product(self):
        svc = self._make_service()
        svc.add_product(self._make_product())
        assert svc.product_count == 1

    def test_add_duplicate_sku_raises(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A"))
        with pytest.raises(ValueError, match="already exists"):
            svc.add_product(self._make_product(sku="A"))

    def test_remove_product(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A"))
        removed = svc.remove_product("A")
        assert removed.sku == "A"
        assert svc.product_count == 0

    def test_remove_nonexistent_raises(self):
        svc = self._make_service()
        with pytest.raises(KeyError, match="not found"):
            svc.remove_product("NOPE")

    def test_get_product(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="X"))
        p = svc.get_product("X")
        assert p.sku == "X"

    def test_get_product_not_found_raises(self):
        svc = self._make_service()
        with pytest.raises(KeyError, match="not found"):
            svc.get_product("NOPE")

    def test_search_products_by_name(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A", name="Red Widget"))
        svc.add_product(self._make_product(sku="B", name="Blue Gadget"))
        results = svc.search_products("widget")
        assert len(results) == 1
        assert results[0].name == "Red Widget"

    def test_search_products_by_description(self):
        svc = self._make_service()
        p = Product(name="Item", price=5, sku="C", description="A fine widget")
        svc.add_product(p)
        results = svc.search_products("widget")
        assert len(results) == 1

    def test_get_products_by_category(self):
        svc = self._make_service()
        p1 = Product(name="A", price=5, sku="1", category="electronics")
        p2 = Product(name="B", price=10, sku="2", category="clothing")
        svc.add_product(p1)
        svc.add_product(p2)
        results = svc.get_products_by_category("electronics")
        assert len(results) == 1
        assert results[0].name == "A"

    def test_get_low_stock_products(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A", qty=2))
        svc.add_product(self._make_product(sku="B", qty=10))
        results = svc.get_low_stock_products(threshold=5)
        assert len(results) == 1
        assert results[0].sku == "A"

    def test_get_total_inventory_value(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A", price=10, qty=5))
        svc.add_product(self._make_product(sku="B", price=20, qty=3))
        assert svc.get_total_inventory_value() == 110.0

    def test_restock_product(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A", qty=5))
        svc.restock_product("A", 10)
        assert svc.get_product("A").quantity == 15

    def test_sell_product_success(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A", qty=5))
        assert svc.sell_product("A", 3) is True
        assert svc.get_product("A").quantity == 2

    def test_sell_product_insufficient_stock(self):
        svc = self._make_service()
        svc.add_product(self._make_product(sku="A", qty=2))
        assert svc.sell_product("A", 5) is False
