from dataclasses import dataclass
from core.metadata.base import FileMetadata

@dataclass
class CsvMetadata(FileMetadata):
    delimitador: str
    encoding: str
    filas: int
    columnas: int
