from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict

@dataclass
class GenericFileMetadata:
    ruta: Path
    nombre: str
    extension: str
    tamano_bytes: int
    fecha_creacion: str
    fecha_modificacion: str

    def to_json(self):
        import json
        from dataclasses import asdict

        def convert(obj):
            if isinstance(obj, Path):
                return str(obj)
            return obj

        return json.dumps(asdict(self), indent=4, ensure_ascii=False, default=convert)


