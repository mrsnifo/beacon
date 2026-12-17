from .database.database import Database
from .settings import Settings
from robyn import Robyn

__all__ = ('App',)

class _DatabaseSentinel:
    """Sentinel class to handle database access before initialization."""

    __slots__ = ()

    def __getattr__(self, attr: str) -> None:
        msg = (
            "Cannot access 'database' before the application is fully "
            "initialized. Wait for the application startup to complete."
        )
        raise AttributeError(msg)


_database = _DatabaseSentinel()


class App(Robyn):
    def __init__(self) -> None:
        super().__init__(__file__)

        self.settings = Settings()
        self.database: Database | _DatabaseSentinel = _database

        self.startup_handler(self.on_startup)
        self.shutdown_handler(self.on_shutdown)

    async def on_startup(self) -> None:
        self.database = Database(
            self.settings.DATABASE_URL,
            echo=self.settings.SQL_ECHO,
        )

    async def on_shutdown(self) -> None:
        if self.database is not _database:
            await self.database.dispose()
