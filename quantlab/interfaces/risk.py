"""Risk management interface definitions."""

from typing import Protocol


class RiskModel(Protocol):
    """Risk management interface."""

    def assess(self) -> None:
        """Assess risk."""
        ...
