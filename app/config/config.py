from pathlib import Path
from dotenv import load_dotenv
import os

# Cargar variables de .env
load_dotenv()

BASE_PATH = Path(__file__).resolve().parent.parent

DB_TYPE = "postgres" # "oracle"

# POSTGRES = {
#     "dsn": "dbname=muhoco user=nian password=8203 host=localhost port=5435"
# }

POSTGRES = {
    "dsn": os.getenv("POSTGRES_DSN")
}

ORACLE = {
    "user": os.getenv("ORACLE_USER", "system"),
    "password": os.getenv("ORACLE_PASSWORD", "oracle"),
    "dsn": os.getenv("ORACLE_DSN", "localhost/XEPDB1")
}

MATRIZ_FILES = [
    "data/productos.csv",
    "data/clientes.xlsx"
]

FILE_PATH = {
    "file_structure": BASE_PATH / "config/file_structures.json" 
}

