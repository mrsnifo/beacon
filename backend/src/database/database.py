"""
The MIT License (MIT)

Copyright (c) 2026-present Snifo

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the "Software"),
to deal in the Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NON-INFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
"""

from __future__ import annotations

from robyn.logger import logger
from .session import Session
from .engine import Engine


class Database:
    """
    Manage the database engine and session factory.

    Parameters
    ----------
    database_url: str
        Database connection URL.
    echo: bool, default=False
        Enable SQL query logging.
    """

    __slots__ = ('engine', 'session')

    def __init__(self, database_url: str, echo: bool = False) -> None:
        self.engine = Engine(database_url, echo=echo)
        self.session = Session(self.engine)
        logger.info("Database initialized.")

    async def dispose(self) -> None:
        await self.engine.dispose()
        logger.info("Database engine disposed.")

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"engine={self.engine!r}, "
            f"session={self.session!r})"
        )
