import logging
from typing import Any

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


def setup_logging(handler: logging.Handler = MISSING,
                  level: int = MISSING,
                  root: bool = True
                  ) -> None:
    """Setup logging configuration."""

    # Use provided handler or default to console
    handler = handler or logging.StreamHandler()

    # Set formatter with timestamp, level, and message
    handler.setFormatter(logging.Formatter(
        '[{asctime}] [{levelname}] {name}: {message}',
        '%Y-%m-%d %H:%M:%S',
        style='{'
    ))

    logger = logging.getLogger() if root else logging.getLogger(__name__.split('.')[0])
    logger.setLevel(level if level is not MISSING else logging.INFO)
    logger.addHandler(handler)
