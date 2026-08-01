"""Base provider definitions."""

from typing import Any


class BaseProvider:
    """Base class for data providers."""

    def fetch(self) -> Any:
        """Fetch data."""
        # TODO: Implement provider fetch.
        return None
