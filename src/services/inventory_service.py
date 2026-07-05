"""Inventory management service."""

from src.models.product import Product


class InventoryService:
    """Service for managing product inventory."""

    def __init__(self) -> None:
        """Initialize the inventory service."""
        self._products: dict[str, Product] = {}

    @property
    def product_count(self) -> int:
        """Get the number of products in inventory."""
        return len(self._products)

    def add_product(self, product: Product) -> None:
        """Add a product to the inventory.

        Raises:
            ValueError: If a product with the same SKU already exists.
        """
        if product.sku in self._products:
            raise ValueError(f"Product with SKU '{product.sku}' already exists")
        self._products[product.sku] = product

    def remove_product(self, sku: str) -> Product:
        """Remove a product from the inventory.

        Raises:
            KeyError: If no product with the given SKU exists.
        """
        if sku not in self._products:
            raise KeyError(f"Product with SKU '{sku}' not found")
        return self._products.pop(sku)

    def get_product(self, sku: str) -> Product:
        """Get a product by SKU.

        Raises:
            KeyError: If no product with the given SKU exists.
        """
        if sku not in self._products:
            raise KeyError(f"Product with SKU '{sku}' not found")
        return self._products[sku]

    def search_products(self, query: str) -> list[Product]:
        """Search products by name or description."""
        query_lower = query.lower()
        return [
            p
            for p in self._products.values()
            if query_lower in p.name.lower() or query_lower in p.description.lower()
        ]

    def get_products_by_category(self, category: str) -> list[Product]:
        """Get all products in a specific category."""
        return [
            p for p in self._products.values() if p.category == category
        ]

    def get_low_stock_products(self, threshold: int = 5) -> list[Product]:
        """Get products with stock below the threshold."""
        return [
            p for p in self._products.values() if p.quantity < threshold
        ]

    def get_total_inventory_value(self) -> float:
        """Calculate the total value of all inventory."""
        return sum(p.price * p.quantity for p in self._products.values())

    def restock_product(self, sku: str, amount: int) -> None:
        """Restock a product by SKU.

        Raises:
            KeyError: If no product with the given SKU exists.
        """
        product = self.get_product(sku)
        product.restock(amount)

    def sell_product(self, sku: str, amount: int = 1) -> bool:
        """Sell a product by SKU.

        Returns:
            True if the sale was successful, False if insufficient stock.

        Raises:
            KeyError: If no product with the given SKU exists.
        """
        product = self.get_product(sku)
        return product.sell(amount)
