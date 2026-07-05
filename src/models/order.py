"""Order model."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class OrderStatus(Enum):
    """Order status enumeration."""

    PENDING = "pending"
    CONFIRMED = "confirmed"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


@dataclass
class OrderItem:
    """Represents a single item in an order."""

    product_name: str
    quantity: int
    unit_price: float

    def __post_init__(self) -> None:
        """Validate order item data."""
        if not self.product_name or not self.product_name.strip():
            raise ValueError("Product name cannot be empty")
        if self.quantity < 1:
            raise ValueError("Quantity must be at least 1")
        if self.unit_price < 0:
            raise ValueError("Unit price cannot be negative")

    @property
    def total_price(self) -> float:
        """Calculate total price for this item."""
        return self.quantity * self.unit_price


@dataclass
class Order:
    """Represents a customer order."""

    order_id: str
    customer_email: str
    items: list[OrderItem] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    notes: str = ""

    def __post_init__(self) -> None:
        """Validate order data after initialization."""
        if not self.order_id or not self.order_id.strip():
            raise ValueError("Order ID cannot be empty")
        if not self.customer_email or not self.customer_email.strip():
            raise ValueError("Customer email cannot be empty")
        if "@" not in self.customer_email or "." not in self.customer_email.split("@")[-1]:
            raise ValueError(f"Invalid customer email format: {self.customer_email}")

    @property
    def total(self) -> float:
        """Calculate the total order amount."""
        return sum(item.total_price for item in self.items)

    @property
    def item_count(self) -> int:
        """Get the total number of items in the order."""
        return sum(item.quantity for item in self.items)

    def add_item(self, item: OrderItem) -> None:
        """Add an item to the order.

        Raises:
            ValueError: If the order is not in PENDING status.
        """
        if self.status != OrderStatus.PENDING:
            raise ValueError("Can only add items to pending orders")
        self.items.append(item)

    def remove_item(self, product_name: str) -> bool:
        """Remove an item from the order by product name.

        Returns:
            True if the item was removed, False if not found.

        Raises:
            ValueError: If the order is not in PENDING status.
        """
        if self.status != OrderStatus.PENDING:
            raise ValueError("Can only remove items from pending orders")
        for i, item in enumerate(self.items):
            if item.product_name == product_name:
                self.items.pop(i)
                return True
        return False

    def confirm(self) -> None:
        """Confirm the order.

        Raises:
            ValueError: If the order has no items or is not pending.
        """
        if self.status != OrderStatus.PENDING:
            raise ValueError("Can only confirm pending orders")
        if not self.items:
            raise ValueError("Cannot confirm an order with no items")
        self.status = OrderStatus.CONFIRMED

    def ship(self) -> None:
        """Mark the order as shipped.

        Raises:
            ValueError: If the order is not confirmed.
        """
        if self.status != OrderStatus.CONFIRMED:
            raise ValueError("Can only ship confirmed orders")
        self.status = OrderStatus.SHIPPED

    def deliver(self) -> None:
        """Mark the order as delivered.

        Raises:
            ValueError: If the order is not shipped.
        """
        if self.status != OrderStatus.SHIPPED:
            raise ValueError("Can only deliver shipped orders")
        self.status = OrderStatus.DELIVERED

    def cancel(self) -> None:
        """Cancel the order.

        Raises:
            ValueError: If the order is already delivered or cancelled.
        """
        if self.status in (OrderStatus.DELIVERED, OrderStatus.CANCELLED):
            raise ValueError("Cannot cancel delivered or already cancelled orders")
        self.status = OrderStatus.CANCELLED

    def to_dict(self) -> dict:
        """Convert order to a dictionary representation."""
        return {
            "order_id": self.order_id,
            "customer_email": self.customer_email,
            "items": [
                {
                    "product_name": item.product_name,
                    "quantity": item.quantity,
                    "unit_price": item.unit_price,
                    "total_price": item.total_price,
                }
                for item in self.items
            ],
            "total": self.total,
            "item_count": self.item_count,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "notes": self.notes,
        }
