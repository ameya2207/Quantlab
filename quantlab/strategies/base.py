"""Base strategy definitions."""

from typing import Any


class StrategyBase:
    """Base class for trading strategies."""

    def generate_signals(self, data: Any) -> Any:
        """Generate signals from input data."""
        # TODO: Implement base strategy logic.
        return None
