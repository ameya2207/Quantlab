"""Candle model definitions."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Candle:
    """Represents a single market candle."""

    time: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float
    # TODO: Add additional candle fields as needed.
