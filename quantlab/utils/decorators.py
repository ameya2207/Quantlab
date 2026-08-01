"""Decorator utilities."""

from typing import Any, Callable, TypeVar


F = TypeVar("F", bound=Callable[..., Any])


def noop_decorator(func: F) -> F:
    """No-op decorator placeholder."""
    # TODO: Implement useful decorators.
    return func
