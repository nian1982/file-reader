import psycopg2
from psycopg2.extras import execute_values
from typing import Iterable

from core.database.base import DatabaseAdapter


class PostgresAdapter(DatabaseAdapter):

    def __init__(self, dsn: str):
        self.dsn = dsn
        self.conn = None
        self.cursor = None


    def connect(self) -> None:
        self.conn = psycopg2.connect(self.dsn)
        self.cursor = self.conn.cursor()


    def close(self) -> None:
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()


    def execute_ddl(self, query: str) -> None:
        self.cursor.execute(query)


    def execute_dml(
        self,
        query: str,
        params: tuple | None = None
    ) -> int:
        self.cursor.execute(query, params)
        return self.cursor.rowcount


    def execute_select(
        self,
        query: str,
        params: tuple | None = None
    ) -> list[tuple]:
        self.cursor.execute(query, params)
        return self.cursor.fetchall()


    def execute_many(
        self,
        query: str,
        params: Iterable[tuple],
        batch_size: int = 1000
    ) -> int:
        execute_values(self.cursor, query, params, page_size=batch_size)
        return len(list(params))


    def commit(self) -> None:
        self.conn.commit()


    def rollback(self) -> None:
        self.conn.rollback()
