"""Strategy interface definitions."""

from typing import Protocol


class Strategy(Protocol):
    """Trading strategy interface."""

    def generate_signals(self) -> None:
        """Generate trading signals."""
        ...
