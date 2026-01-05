from core.database.factory import DatabaseFactory
from core.database.session import DatabaseSession
from app.config.config import DB_TYPE, POSTGRES, ORACLE
from core.logging.logger_instance import logger
import pandas as pd


CREATE_TABLE = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100),
        active BOOLEAN DEFAULT TRUE 
    )
"""


# INSERT_SQL = "INSERT INTO users (name, email) VALUES (%s, %s)"
INSERT_SQL = "INSERT INTO users (name, email) VALUES %s"

SELECT_SQL = "SELECT * FROM users"

DATA = [
    ("Juan", "juan@mail.com"),
    ("Ana", "ana@mail.com"),
    ("Pedro", "pedro@mail.com"),
]


def main():
    config = POSTGRES if DB_TYPE == "postgres" else ORACLE
    adapter = DatabaseFactory.create(DB_TYPE, **config)

    # UNA conexión para TODO el proceso
    with DatabaseSession(adapter) as db:
        # db.execute_ddl(CREATE_TABLE)
        # rows = db.execute_many(INSERT_SQL, DATA)
        # logger.info(f"Filas insertadas: {rows}")

        resultados = db.execute_select(SELECT_SQL)

        logger.info("Datos obtenidos")
        for fila in resultados:
            print(fila)

    



def test_repository():
    from core.repositories.dynamic_repository import DynamicRepository

    config = POSTGRES if DB_TYPE == "postgres" else ORACLE
    adapter = DatabaseFactory.create(DB_TYPE, **config)

    # cada vez que se quiera ejecutar algo debe ser dentro de la sesion
    with DatabaseSession(adapter) as db:
        users_repo = DynamicRepository(
            db=db,
            table="users",
            allowed_columns={"id", "name", "email", "active"}
        )


        # # INSERT dinámico
        # users_repo.insert_many([
        #     {"name": "Juan", "email": "juan@mail.com"},
        #     {"name": "Ana", "email": "ana@mail.com"}
        # ])


        # # UPDATE dinámico con filtro
        # res_update_where = users_repo.update_where(
        #     set_values={"active": False},
        #     where={"name": "Juan"}
        # )
        # logger.info(f"actualizados con where: {res_update_where}")


        # # UPDATE masivo con VALUES
        # res_update = users_repo.bulk_update_from_values(
        # key_column="id",
        # update_columns=["email"],
        # data=[
        #         {"id": 1, "email": "nuevo1@mail.com"},
        #         {"id": 2, "email": "nuevo2@mail.com"}
        #     ]
        # )

        # logger.info(f"Registros actualizados: {res_update}")

        # df = pd.DataFrame([
        #     {"id": 5, "name": "Juan", "email": "juan@mail.com"}
        # ])

        # result = users_repo.insert_many(df)
        # logger.info(f"Insercion de un df:\n {result}")

        result = users_repo.select()
        logger.info(f"select:\n {result}")

        # Ejemplo select para uno o varios registros, retornando dict | df
        # result = repo.select(where={"id": 1})
        # if result["success"]:
        #     print(result["data"])  # [(1, "Ana", 26, "ana@mail.com")]

        # result = repo.select(limit=10000, as_df=True)
        # if result["success"]:
        #     df = result["data"]
        #     # Ahora df es un DataFrame y puedes hacer merge, agrupaciones, porcentajes, etc.


if __name__ == "__main__":
    test_repository()

    # logger.debug("Debug de desarrollo")
    # logger.info("Información general")
    # # main()
    # test_repository()

    # from commands.matriz import execute

    # # Ruta de un archivo de prueba
    # filepath = "data/productos.csv"

    # # Llamar a la función execute
    # df = execute(filepath)

    # print("Datos procesados:")
    # print(df.head()) 
