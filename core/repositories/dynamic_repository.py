from core.repositories.base import BaseRepository
from typing import Union
import pandas as pd

class DynamicRepository(BaseRepository):
    """
    Repository genérico y SEGURO
    - No permite SQL Injection
    - Usa whitelist de columnas
    """


    def __init__(self, db, table: str, allowed_columns: set[str]):
        super().__init__(db)
        self.table = table
        self.allowed_columns = allowed_columns


    # ---------- VALIDACIONES INTERNAS ----------


    def _validate_columns(self, columns: list[str]):
        invalid = set(columns) - self.allowed_columns
        if invalid:
            raise ValueError(f"Columnas no permitidas: {invalid}")


    # ---------- INSERT DINÁMICO ----------

# # solo diccionario
#     def insert_many(self, rows: list[dict]) -> int:
#         if not rows:
#             return 0

#         columns = list(rows[0].keys())
#         self._validate_columns(columns)

#         values = [tuple(row[col] for col in columns) for row in rows]

#         cols_sql = ", ".join(columns)
#         sql = f"INSERT INTO {self.table} ({cols_sql}) VALUES %s"

#         return self.db.execute_many(sql, values)

    
#  felxible df/diccionario
    def insert_many(self, rows: Union[list[dict], pd.DataFrame]) -> dict:
        try:
            if isinstance(rows, pd.DataFrame):
                columns = list(rows.columns)
                self._validate_columns(columns)
                values = list(rows.itertuples(index=False, name=None))
            else:
                if not rows:
                    return {"success": True, "rows_affected": 0, "message": "No hay filas para insertar."}
                columns = list(rows[0].keys())
                self._validate_columns(columns)
                values = [tuple(row[col] for col in columns) for row in rows]

            cols_sql = ", ".join(columns)
            sql = f"INSERT INTO {self.table} ({cols_sql}) VALUES %s"
            rows_inserted = self.db.execute_many(sql, values)

            return {"success": True, "rows_affected": rows_inserted, "message": "Inserción completada correctamente."}

        except Exception as e:
            return {"success": False, "rows_affected": 0, "message": f"Error en inserción: {str(e)}"}

    # def insert_many(self, rows: Union[list[dict], pd.DataFrame]) -> int:
    #     if isinstance(rows, pd.DataFrame):
    #         # Columnas y tuplas directamente desde el DataFrame
    #         columns = list(rows.columns)
    #         values = list(rows.itertuples(index=False, name=None))
    #     else:
    #         if not rows:
    #             return 0
    #         # Validar columnas
    #         columns = list(rows[0].keys())
    #         self._validate_columns(columns)
    #         # Convertir a tuplas
    #         values = [tuple(row[col] for col in columns) for row in rows]

    #     # Construir SQL
    #     cols_sql = ", ".join(columns)
    #     sql = f"INSERT INTO {self.table} ({cols_sql}) VALUES %s"

    #     # Ejecutar inserción masiva
    #     return self.db.execute_many(sql, values)



    # ---------- UPDATE MASIVO CON FILTRO SIMPLE ----------
    def update_where(self, set_values: dict, where: dict) -> dict:
        try:
            self._validate_columns(list(set_values.keys()))
            self._validate_columns(list(where.keys()))

            set_sql = ", ".join(f"{k} = %s" for k in set_values)
            where_sql = " AND ".join(f"{k} = %s" for k in where)
            sql = f"UPDATE {self.table} SET {set_sql} WHERE {where_sql}"
            params = tuple(set_values.values()) + tuple(where.values())

            rows_updated = self.db.execute_dml(sql, params)

            return {"success": True, "rows_affected": rows_updated, "message": "Actualización completada correctamente."}

        except Exception as e:
            return {"success": False, "rows_affected": 0, "message": f"Error en actualización: {str(e)}"}


    # def update_where(self, set_values: dict, where: dict) -> int:
    #     self._validate_columns(list(set_values.keys()))
    #     self._validate_columns(list(where.keys()))


    #     set_sql = ", ".join(f"{k} = %s" for k in set_values)
    #     where_sql = " AND ".join(f"{k} = %s" for k in where)


    #     sql = f"UPDATE {self.table} SET {set_sql} WHERE {where_sql}"
    #     params = tuple(set_values.values()) + tuple(where.values())


    #     return self.db.execute_dml(sql, params)


    # ---------- UPDATE MASIVO CON SELECT / VALUES ----------
    def bulk_update_from_values(self, key_column: str, update_columns: list[str], data: list[dict]) -> dict:
        try:
            # Validar columnas
            self._validate_columns([key_column] + update_columns)

            # Preparar valores
            values = [tuple(row[col] for col in [key_column] + update_columns) for row in data]

            cols_sql = ", ".join([key_column] + update_columns)
            set_sql = ", ".join(f"{col} = v.{col}" for col in update_columns)

            sql = f"""
            UPDATE {self.table} t
            SET {set_sql}
            FROM (VALUES %s) AS v({cols_sql})
            WHERE t.{key_column} = v.{key_column}
            """

            rows_updated = self.db.execute_many(sql, values)

            return {
                "success": True,
                "rows_affected": rows_updated,
                "message": "Actualización masiva completada correctamente."
            }

        except Exception as e:
            return {
                "success": False,
                "rows_affected": 0,
                "message": f"Error en actualización masiva: {str(e)}"
            }


    # def bulk_update_from_values(self, key_column: str, update_columns: list[str], data: list[dict]) -> int:
    #     self._validate_columns([key_column] + update_columns)


    #     values = []
    #     for row in data:
    #         values.append(tuple(row[col] for col in [key_column] + update_columns))


    #     cols_sql = ", ".join([key_column] + update_columns)
    #     set_sql = ", ".join(f"{col} = v.{col}" for col in update_columns)


    #     sql = f"""
    #     UPDATE {self.table} t
    #     SET {set_sql}
    #     FROM (VALUES %s) AS v({cols_sql})
    #     WHERE t.{key_column} = v.{key_column}
    #     """


    #     return self.db.execute_many(sql, values)


    # def select(
    #     self, 
    #     columns: list[str] = None, 
    #     where: dict = None, 
    #     limit: int | None = None
    # ) -> dict:
    #     """
    #     SELECT seguro con auditoría.
    #     - columns: columnas a retornar (todas si es None)
    #     - where: filtro simple de columnas {columna: valor}
    #     - limit: cantidad máxima de filas
    #     """
    #     try:
    #         # Si no se pasan columnas, seleccionar todas
    #         if columns is None:
    #             columns = list(self.allowed_columns)
    #         else:
    #             self._validate_columns(columns)

    #         cols_sql = ", ".join(columns)

    #         sql = f"SELECT {cols_sql} FROM {self.table}"

    #         params = ()
    #         if where:
    #             self._validate_columns(list(where.keys()))
    #             where_sql = " AND ".join(f"{k} = %s" for k in where)
    #             sql += f" WHERE {where_sql}"
    #             params = tuple(where.values())

    #         if limit is not None:
    #             sql += f" LIMIT {limit}"

    #         results = self.db.execute_select(sql, params)

    #         return {
    #             "success": True,
    #             "rows_affected": len(results),
    #             "message": "Consulta ejecutada correctamente.",
    #             "data": results
    #         }

    #     except Exception as e:
    #         return {
    #             "success": False,
    #             "rows_affected": 0,
    #             "message": f"Error en consulta: {str(e)}",
    #             "data": []
    #         }


    def select(
            self, 
            columns: list[str] = None, 
            where: dict = None, 
            limit: int | None = None,
            as_df: bool = False
        ) -> dict:
        """
        SELECT seguro con auditoría.
        - columns: columnas a retornar (todas si es None)
        - where: filtro simple de columnas {columna: valor}
        - limit: cantidad máxima de filas
        - as_df: si True, retorna los datos como DataFrame
        """
        import pandas as pd

        try:
            # Columnas a seleccionar
            if columns is None:
                columns = list(self.allowed_columns)
            else:
                self._validate_columns(columns)

            cols_sql = ", ".join(columns)
            sql = f"SELECT {cols_sql} FROM {self.table}"

            params = ()
            if where:
                self._validate_columns(list(where.keys()))
                where_sql = " AND ".join(f"{k} = %s" for k in where)
                sql += f" WHERE {where_sql}"
                params = tuple(where.values())

            if limit is not None:
                sql += f" LIMIT {limit}"

            results = self.db.execute_select(sql, params)

            # Convertir a DataFrame si se solicita
            if as_df:
                data = pd.DataFrame(results, columns=columns)
            else:
                data = results

            return {
                "success": True,
                "rows_affected": len(results),
                "message": "Consulta ejecutada correctamente.",
                "data": data
            }

        except Exception as e:
            return {
                "success": False,
                "rows_affected": 0,
                "message": f"Error en consulta: {str(e)}",
                "data": pd.DataFrame(columns=columns) if as_df else []
            }
