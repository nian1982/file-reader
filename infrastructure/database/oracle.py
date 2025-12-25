import oracledb
from core.database.base import DatabaseAdapter

class OracleAdapter(DatabaseAdapter):

    def __init__(self, user: str, password: str, dsn: str):
        self.user = user
        self.password = password
        self.dsn = dsn
        self.conn = None
        self.cursor = None


    def connect(self) -> None:
        self.conn = oracledb.connect(
            user=self.user,
            password=self.password,
            dsn=self.dsn
        )
        self.cursor = self.conn.cursor()


    def close(self) -> None:
        self.cursor.close()
        self.conn.close()


    def execute_ddl(self, query: str) -> None:
        self.cursor.execute(query)


    def execute_dml(self, query: str, params=None) -> int:
        self.cursor.execute(query, params or ())
        return self.cursor.rowcount


    def execute_many(self, query: str, params, batch_size: int = 1000) -> int:
        self.cursor.executemany(query, params)
        return self.cursor.rowcount


    def commit(self) -> None:
        self.conn.commit()


    def rollback(self) -> None:
        self.conn.rollback()