from pathlib import Path
from core.file_reader.excel_reader import leer_metadata_excel
from core.file_reader.csv_reader import leer_metadata_csv
# importar otros readers

def metadata_factory(ruta: Path):
    extension = ruta.suffix.lower()

    if extension in (".xlsx", ".xls"):
        return leer_metadata_excel(ruta)
    elif extension == ".csv":
        return leer_metadata_csv(ruta)
    else:
        raise ValueError(f"Tipo de archivo no soportado: {extension}")
