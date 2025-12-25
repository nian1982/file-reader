from infrastructure.database.postgres import PostgresAdapter
from infrastructure.database.oracle import OracleAdapter


class DatabaseFactory:

    @staticmethod
    def create(db_type: str, **config):
        if db_type == "postgres":
            return PostgresAdapter(dsn=config["dsn"])


        if db_type == "oracle":
            return OracleAdapter(
                user=config["user"],
                password=config["password"],
                dsn=config["dsn"]
            )


        raise ValueError(f"DB no soportada: {db_type}")