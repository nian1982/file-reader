"""
YAML file reader.
"""
import os
import yaml
from typing import Union, List
from .interfaces import IFileReader
from .result_models import FileReaderResult


class YAMLReader(IFileReader):
    """
    Reader for YAML files.
    
    Returns native Python data types (dict/list).
    Supports multi-document YAML files.
    """
    
    def read(self, filepath: str, load_all: bool = False, **kwargs) -> FileReaderResult:
        """
        Read a YAML file.
        
        Args:
            filepath: Path to the YAML file
            load_all: If True, load all documents from multi-document YAML
            **kwargs: Additional arguments passed to yaml.safe_load
            
        Returns:
            FileReaderResult containing dict/list or list of dicts
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            if load_all:
                # Load all documents
                data = list(yaml.safe_load_all(f))
            else:
                # Load single document
                data = yaml.safe_load(f)
        
        metadata = {
            'file_size': os.path.getsize(filepath),
            'multi_document': load_all
        }
        
        if isinstance(data, dict):
            metadata['keys'] = list(data.keys())
        elif isinstance(data, list):
            metadata['items'] = len(data)
            if load_all:
                metadata['document_count'] = len(data)
        
        return FileReaderResult(
            data=data,
            file_type='yaml',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """YAML reader doesn't support chunking."""
        return False
