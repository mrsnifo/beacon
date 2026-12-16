
import logging
from typing import Any

from robyn import Robyn

from .utils import setup_logging, MISSING
from .database.database import Database


__all__ = ('App',)

_logger = logging.getLogger(__name__)


class _DatabaseSentinel:
    """Sentinel class to handle database access before initialization."""

    __slots__ = ()

    def __getattr__(self, attr: str) -> None:
        msg = (
            "Cannot access 'database' before the application is fully "
            "initialized. Wait for the application startup to complete."
        )
        raise AttributeError(msg)


_database: Any = _DatabaseSentinel()

DATABASE_URL = ""


class App(Robyn):
    def __init__(self) -> None:
        super().__init__(__file__)

        self.database: Database = _database
        self.startup_handler(self.on_startup)
        self.shutdown_handler(self.on_shutdown)

    async def on_startup(self) -> None:
        self.database = Database(DATABASE_URL, echo=False)
        _logger.info("Database initialized")

    async def on_shutdown(self) -> None:
        if self.database is not _database:
            await self.database.dispose()
            _logger.info("Database connections closed")

    def run(
        self,
        host: str = "127.0.0.1",
        port: int = 8080,
        _check_port: bool = True,
        client_timeout: int = 30,
        keep_alive_timeout: int = 20,
        *,
        log_handler: logging.Handler = MISSING,
        log_level: int = MISSING,
        root_logger: bool = False,
    ) -> None:
        setup_logging(
            handler=log_handler,
            level=log_level,
            root=root_logger,
        )

        self.start(
            host,
            port,
            _check_port,
            client_timeout,
            keep_alive_timeout,
        )
