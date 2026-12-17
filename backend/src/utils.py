import logging
from typing import Any
from enum import Enum

__all__ = ('MISSING', 'setup_logging')


class _MissingSentinel:
    """
    Sentinel type for optional parameters that were not provided.
    """

    __slots__ = ()

    def __eq__(self, other) -> bool:
        return False

    def __bool__(self) -> bool:
        return False

    def __hash__(self) -> int:
        return 0

    def __repr__(self):
        return ''


MISSING: Any = _MissingSentinel()
