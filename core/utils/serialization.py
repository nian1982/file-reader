import json
from dataclasses import asdict
from pathlib import Path

def metadata_to_json(metadata) -> str:
    def convert(obj):
        if isinstance(obj, Path):
            return str(obj)
        return obj

    return json.dumps(
        asdict(metadata),
        indent=4,
        ensure_ascii=False,
        default=convert
    )
