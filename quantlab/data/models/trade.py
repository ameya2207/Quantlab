"""Trade model definitions."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Trade:
    """Represents a trade execution."""

    time: datetime
    symbol: str
    quantity: float
    price: float
    # TODO: Add trade metadata.
