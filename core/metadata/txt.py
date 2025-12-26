from dataclasses import dataclass
from metadata.base import FileMetadata

@dataclass
class TxtMetadata(FileMetadata):
    encoding: str
    lineas: int
