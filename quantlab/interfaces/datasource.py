"""Datasource interface definitions."""

from typing import Protocol


class DataSource(Protocol):
    """Data source interface."""

    def fetch(self) -> None:
        """Fetch data from the source."""
        ...
