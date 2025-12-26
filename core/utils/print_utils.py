import json
from dataclasses import asdict
from pathlib import Path

def print_metadata_json(metadata):
    def convert(obj):
        if isinstance(obj, Path):
            return str(obj)
        return obj
    print(json.dumps(asdict(metadata), indent=4, ensure_ascii=False, default=convert))
