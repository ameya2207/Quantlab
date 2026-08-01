"""Position model definitions."""

from dataclasses import dataclass


@dataclass
class Position:
    """Represents an open position."""

    symbol: str
    quantity: float
    entry_price: float
    # TODO: Add position risk and P&L fields.
