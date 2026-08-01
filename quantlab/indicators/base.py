"""Base indicator definitions."""

from typing import Any


class IndicatorBase:
    """Base class for indicators."""

    def compute(self, data: Any) -> Any:
        """Compute indicator results."""
        # TODO: Implement base indicator computation.
        return None
