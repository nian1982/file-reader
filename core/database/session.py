from core.database.base import DatabaseAdapter

class DatabaseSession:
    """
    Maneja el ciclo de vida de UNA conexión durante todo el proceso
    """

    def __init__(self, adapter: DatabaseAdapter):
        self.adapter = adapter

    def __enter__(self):
        self.adapter.connect()
        return self.adapter

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.adapter.rollback()
        else:
            self.adapter.commit()

        self.adapter.close()