"""Product model."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Product:
    """Represents a product in the catalog."""

    name: str
    price: float
    sku: str
    description: str = ""
    quantity: int = 0
    category: str = "general"
    is_available: bool = True
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate product data after initialization."""
        if not self.name or not self.name.strip():
            raise ValueError("Product name cannot be empty")
        if not self.sku or not self.sku.strip():
            raise ValueError("Product SKU cannot be empty")
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")

    @property
    def is_in_stock(self) -> bool:
        """Check if the product is in stock."""
        return self.quantity > 0 and self.is_available

    def apply_discount(self, percentage: float) -> float:
        """Apply a discount and return the new price.

        Raises:
            ValueError: If percentage is not between 0 and 100.
        """
        if percentage < 0 or percentage > 100:
            raise ValueError("Discount percentage must be between 0 and 100")
        discount_amount = self.price * (percentage / 100)
        self.price -= discount_amount
        return self.price

    def restock(self, amount: int) -> None:
        """Add stock to the product.

        Raises:
            ValueError: If amount is negative.
        """
        if amount < 0:
            raise ValueError("Restock amount cannot be negative")
        self.quantity += amount

    def sell(self, amount: int = 1) -> bool:
        """Sell a given amount of the product.

        Returns:
            True if the sale was successful, False if insufficient stock.

        Raises:
            ValueError: If amount is less than 1.
        """
        if amount < 1:
            raise ValueError("Sell amount must be at least 1")
        if self.quantity < amount:
            return False
        self.quantity -= amount
        return True

    def to_dict(self) -> dict:
        """Convert product to a dictionary representation."""
        return {
            "name": self.name,
            "price": self.price,
            "sku": self.sku,
            "description": self.description,
            "quantity": self.quantity,
            "category": self.category,
            "is_available": self.is_available,
            "is_in_stock": self.is_in_stock,
            "created_at": self.created_at.isoformat(),
        }
