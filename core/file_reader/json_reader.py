"""
JSON file reader with native data type support.
"""
import os
import json
from typing import Union, Optional
import pandas as pd
from .interfaces import IFileReader
from .result_models import FileReaderResult
import json
from typing import Optional
from core.metadata.json import JsonMetadata
from core.utils.filesystem import obtener_metadata_base


class JSONReader(IFileReader):
    """
    Reader for JSON files.
    
    Returns native Python data types (dict/list) by default,
    or can convert to DataFrame if requested.
    Supports JSON Lines format (.jsonl).
    """
    
    def read(self, filepath: str, as_dataframe: bool = False, 
             lines: Optional[bool] = None, **kwargs) -> FileReaderResult:
        """
        Read a JSON file.
        
        Args:
            filepath: Path to the JSON file
            as_dataframe: If True, convert to DataFrame (for array of objects)
            lines: If True, read as JSON Lines format. If None, auto-detect.
            **kwargs: Additional arguments passed to json.load or pd.read_json
            
        Returns:
            FileReaderResult containing dict/list or DataFrame
        """
        # Auto-detect JSON Lines format
        if lines is None:
            lines = self._is_jsonl(filepath)
        
        metadata = {
            'file_size': os.path.getsize(filepath),
            'format': 'jsonl' if lines else 'json',
            'as_dataframe': as_dataframe
        }
        
        if as_dataframe or lines:
            # Use pandas for DataFrame conversion or JSON Lines
            orient = kwargs.pop('orient', 'records' if lines else None)
            data = pd.read_json(filepath, lines=lines, orient=orient, **kwargs)
            metadata['rows'] = len(data)
            metadata['columns'] = len(data.columns)
        else:
            # Read as native Python types
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f, **kwargs)
            
            if isinstance(data, dict):
                metadata['keys'] = list(data.keys())
            elif isinstance(data, list):
                metadata['items'] = len(data)
        
        return FileReaderResult(
            data=data,
            file_type='json',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """JSON reader supports chunking for JSON Lines format."""
        return True  # Can chunk JSON Lines
    
    def _is_jsonl(self, filepath: str) -> bool:
        """
        Detect if file is in JSON Lines format.
        
        Args:
            filepath: Path to the file
            
        Returns:
            True if file appears to be JSON Lines format
        """
        fp = str(filepath)  # 🔹 forzar string

        # Check file extension
        if fp.endswith('.jsonl') or fp.endswith('.ndjson'):
            return True

        # Check first few lines
        try:
            with open(fp, 'r', encoding='utf-8') as f:
                first_line = f.readline().strip()
                second_line = f.readline().strip()

                if first_line and second_line:
                    json.loads(first_line)
                    json.loads(second_line)
                    return True
        except (json.JSONDecodeError, Exception):
            pass

        return False
    

    def leer_metadata_json(filepath: str) -> JsonMetadata:
        base = obtener_metadata_base(filepath)

        with open(filepath, "r", encoding="utf-8") as f:
            contenido = json.load(f)

        # Determinar tipo y conteos
        if isinstance(contenido, dict):
            contenido_tipo = "dict"
            cantidad_items = len(contenido.keys())
            llaves = list(contenido.keys())
        elif isinstance(contenido, list):
            contenido_tipo = "list"
            cantidad_items = len(contenido)
            llaves = []
        else:
            contenido_tipo = type(contenido).__name__
            cantidad_items = 1
            llaves = []

        return JsonMetadata(
            **base,
            contenido_tipo=contenido_tipo,
            cantidad_items=cantidad_items,
            llaves=llaves
        )
