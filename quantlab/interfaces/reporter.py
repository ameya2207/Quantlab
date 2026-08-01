"""Reporting interface definitions."""

from typing import Protocol


class Reporter(Protocol):
    """Reporting interface."""

    def generate_report(self) -> None:
        """Generate a report."""
        ...
