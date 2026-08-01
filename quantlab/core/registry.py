"""Registry module for shared resources."""

from typing import Any, Dict


_registry: Dict[str, Any] = {}


def register(key: str, value: Any) -> None:
    """Register a shared value."""
    _registry[key] = value


def get_registered(key: str) -> Any:
    """Get a registered value."""
    return _registry.get(key)
