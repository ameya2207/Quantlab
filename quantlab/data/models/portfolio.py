"""Portfolio model definitions."""

from dataclasses import dataclass
from typing import List

from .position import Position


@dataclass
class Portfolio:
    """Represents a portfolio of positions."""

    positions: List[Position]
    # TODO: Add portfolio metrics and methods.
