from dataclasses import dataclass, asdict
from core.metadata.generic import GenericFileMetadata
from pathlib import Path
import json

@dataclass
class ExcelMetadata(GenericFileMetadata):
    cantidad_hojas: int
    hoja_activa: str
    hojas: list
    filas_por_hoja: dict
    columnas_por_hoja: dict

    def to_json(self):
        def convert(obj):
            if isinstance(obj, Path):
                return str(obj)
            return obj

        return json.dumps(asdict(self), indent=4, ensure_ascii=False, default=convert)
