"""Order model definitions."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Order:
    """Represents an order."""

    order_id: str
    symbol: str
    quantity: float
    price: float
    created_at: datetime
    # TODO: Add order status and metadata.
