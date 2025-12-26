"""
File reader module for reading various file formats.

Provides a unified interface for reading CSV, Excel, JSON, XML, TXT, YAML,
and Parquet files with automatic format detection and memory-efficient processing.
"""
from .file_reader import FileReader
from .result_models import FileReaderResult
from .interfaces import IFileReader
from .reader_registry import ReaderRegistry

# Readers
from .csv_reader import CSVReader
from .excel_reader import ExcelReader
from .json_reader import JSONReader
from .xml_reader import XMLReader
from .txt_reader import TXTReader
from .yaml_reader import YAMLReader
from .parquet_reader import ParquetReader

__all__ = [
    'FileReader',
    'FileReaderResult',
    'IFileReader',
    'ReaderRegistry',
    'CSVReader',
    'ExcelReader',
    'JSONReader',
    'XMLReader',
    'TXTReader',
    'YAMLReader',
    'ParquetReader',
]
