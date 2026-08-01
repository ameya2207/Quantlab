"""Indicator interface definitions."""

from typing import Protocol


class Indicator(Protocol):
    """Indicator interface."""

    def compute(self) -> None:
        """Compute indicator values."""
        ...
