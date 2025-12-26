"""
Main file reader facade with registry pattern.
"""
import os
from typing import Iterator, List, Optional
from .interfaces import IFileReader
from .result_models import FileReaderResult
from .reader_registry import ReaderRegistry
from .csv_reader import CSVReader
from .excel_reader import ExcelReader
from .json_reader import JSONReader
from .xml_reader import XMLReader
from .txt_reader import TXTReader
from .yaml_reader import YAMLReader
from .parquet_reader import ParquetReader


class FileReader:
    """
    Main facade for reading files of various formats.
    
    Uses the registry pattern to dynamically select the appropriate reader
    based on file extension. Supports automatic format detection and
    memory-efficient chunked reading for large files.
    """
    
    def __init__(self):
        """Initialize the file reader and register all available readers."""
        self.registry = ReaderRegistry.get_instance()
        self._register_default_readers()
    
    def _register_default_readers(self):
        """Register all default file readers."""
        # CSV
        self.registry.register(CSVReader, ['.csv', '.tsv'])
        
        # Excel
        self.registry.register(ExcelReader, ['.xlsx', '.xls', '.xlsm'])
        
        # JSON
        self.registry.register(JSONReader, ['.json', '.jsonl', '.ndjson'])
        
        # XML
        self.registry.register(XMLReader, ['.xml'])
        
        # Text
        self.registry.register(TXTReader, ['.txt', '.text', '.log'])
        
        # YAML
        self.registry.register(YAMLReader, ['.yaml', '.yml'])
        
        # Parquet
        self.registry.register(ParquetReader, ['.parquet', '.pq'])
    
    def read(self, filepath: str, **kwargs) -> FileReaderResult:
        """
        Read a file and return its contents.
        
        Args:
            filepath: Path to the file to read
            **kwargs: Reader-specific arguments
            
        Returns:
            FileReaderResult containing the data and metadata
            
        Raises:
            ValueError: If file format is not supported
            FileNotFoundError: If file doesn't exist
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        
        # Get file extension
        _, ext = os.path.splitext(filepath)
        ext = ext.lower()
        
        # Get reader from registry
        reader_class = self.registry.get_reader(ext)
        
        if not reader_class:
            # Try content-based detection
            reader_class = self._detect_reader_by_content(filepath)
        
        if not reader_class:
            raise ValueError(
                f"Unsupported file format: {ext}\n"
                f"Supported formats: {', '.join(self.get_supported_formats())}"
            )
        
        # Instantiate and use reader
        reader: IFileReader = reader_class()
        return reader.read(filepath, **kwargs)
    
    def read_chunked(self, filepath: str, chunksize: int, **kwargs) -> Iterator[FileReaderResult]:
        """
        Read a file in chunks for memory-efficient processing.
        
        Args:
            filepath: Path to the file to read
            chunksize: Number of rows per chunk
            **kwargs: Reader-specific arguments
            
        Yields:
            FileReaderResult for each chunk
            
        Raises:
            ValueError: If file format doesn't support chunking
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        
        # Get file extension
        _, ext = os.path.splitext(filepath)
        ext = ext.lower()
        
        # Get reader from registry
        reader_class = self.registry.get_reader(ext)
        
        if not reader_class:
            raise ValueError(f"Unsupported file format: {ext}")
        
        # Check if reader supports chunking
        reader: IFileReader = reader_class()
        if not reader.supports_chunking():
            raise ValueError(f"Reader for {ext} files doesn't support chunking")
        
        # Read in chunks
        result = reader.read(filepath, chunksize=chunksize, **kwargs)
        
        # If result contains an iterator, yield from it
        if hasattr(result.data, '__iter__') and not isinstance(result.data, (str, dict)):
            for chunk in result.data:
                yield FileReaderResult(
                    data=chunk,
                    file_type=result.file_type,
                    metadata={**result.metadata, 'chunk': True}
                )
        else:
            yield result
    
    def get_supported_formats(self) -> List[str]:
        """
        Get a list of all supported file formats.
        
        Returns:
            List of supported file extensions
        """
        return self.registry.list_supported_extensions()
    
    def is_supported(self, filepath: str) -> bool:
        """
        Check if a file format is supported.
        
        Args:
            filepath: Path to the file or extension
            
        Returns:
            True if supported, False otherwise
        """
        _, ext = os.path.splitext(filepath)
        return self.registry.is_supported(ext)
    
    def _detect_reader_by_content(self, filepath: str) -> Optional[type]:
        """
        Attempt to detect the file format by examining content.
        
        Args:
            filepath: Path to the file
            
        Returns:
            Reader class if detected, None otherwise
        """
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                first_chars = f.read(100).strip()
                
                # Check for JSON
                if first_chars.startswith('{') or first_chars.startswith('['):
                    return JSONReader
                
                # Check for XML
                if first_chars.startswith('<?xml') or first_chars.startswith('<'):
                    return XMLReader
                
                # Check for CSV (contains commas or semicolons)
                first_line = first_chars.split('\n')[0]
                if ',' in first_line or ';' in first_line or '\t' in first_line:
                    return CSVReader
        except Exception:
            pass
        
        # Try Excel as last resort
        try:
            import pandas as pd
            pd.read_excel(filepath, nrows=1)
            return ExcelReader
        except Exception:
            pass
        
        return None
