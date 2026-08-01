"""Broker interface definitions."""

from typing import Protocol


class Broker(Protocol):
    """Broker interface."""

    def execute_order(self) -> None:
        """Execute an order through the broker."""
        ...
