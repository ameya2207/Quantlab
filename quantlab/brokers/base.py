"""Base broker module."""

from typing import Any


class BrokerBase:
    """Base broker adapter."""

    def execute(self, order: Any) -> Any:
        """Execute an order through the broker."""
        # TODO: Implement broker execution with common interface.
        return None
