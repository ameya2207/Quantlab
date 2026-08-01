"""Optimization interface definitions."""

from typing import Protocol


class Optimizer(Protocol):
    """Optimizer interface."""

    def optimize(self) -> None:
        """Run optimization."""
        ...
