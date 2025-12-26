"""
CSV file reader with advanced features.
"""
import os
import csv
import chardet
import pandas as pd
from pathlib import Path
from dataclasses import asdict
from .interfaces import IFileReader
from typing import Iterator, Optional
from core.metadata.csv import CsvMetadata
from .result_models import FileReaderResult
from core.utils.filesystem import obtener_metadata_base


class CSVReader(IFileReader):
    """
    Reader for CSV files with automatic delimiter and encoding detection.
    
    Supports chunked reading for memory-efficient processing of large files.
    """
    
    def read(self, filepath: str, chunksize: Optional[int] = None, **kwargs) -> FileReaderResult:
        """
        Read a CSV file.
        
        Args:
            filepath: Path to the CSV file
            chunksize: If specified, return an iterator of chunks instead of full DataFrame
            **kwargs: Additional arguments passed to pd.read_csv
            
        Returns:
            FileReaderResult containing DataFrame or iterator of DataFrames
        """
        # Detect encoding if not specified
        encoding = kwargs.get('encoding') or self._detect_encoding(filepath)
        kwargs['encoding'] = encoding
        
        # Detect delimiter if not specified
        if 'delimiter' not in kwargs and 'sep' not in kwargs:
            delimiter = self._detect_delimiter(filepath, encoding)
            kwargs['sep'] = delimiter
        
        # Read the file
        if chunksize:
            # Return iterator for chunked reading
            data = pd.read_csv(filepath, chunksize=chunksize, **kwargs)
        else:
            data = pd.read_csv(filepath, **kwargs)
        
        metadata = {
            'encoding': encoding,
            'delimiter': kwargs.get('sep', ','),
            'file_size': os.path.getsize(filepath),
            'chunked': chunksize is not None
        }
        
        if not chunksize and isinstance(data, pd.DataFrame):
            metadata['rows'] = len(data)
            metadata['columns'] = len(data.columns)
        
        return FileReaderResult(
            data=data,
            file_type='csv',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """CSV reader supports chunked reading."""
        return True
    
    def _detect_encoding(self, filepath: str, sample_size: int = 10000) -> str:
        """
        Detect the encoding of a file.
        
        Args:
            filepath: Path to the file
            sample_size: Number of bytes to sample
            
        Returns:
            Detected encoding (defaults to 'utf-8' if detection fails)
        """
        try:
            with open(filepath, 'rb') as f:
                raw_data = f.read(sample_size)
                result = chardet.detect(raw_data)
                encoding = result.get('encoding', 'utf-8')
                # Fallback to utf-8 if detection is uncertain
                if result.get('confidence', 0) < 0.7:
                    encoding = 'utf-8'
                return encoding
        except Exception:
            return 'utf-8'
    
    def _detect_delimiter(self, filepath: str, encoding: str = 'utf-8', sample_lines: int = 5) -> str:
        """
        Detect the delimiter used in a CSV file.
        
        Args:
            filepath: Path to the file
            encoding: File encoding
            sample_lines: Number of lines to sample
            
        Returns:
            Detected delimiter (defaults to ',' if detection fails)
        """
        try:
            with open(filepath, 'r', encoding=encoding, errors='ignore') as f:
                # Read sample lines
                sample = ''.join([f.readline() for _ in range(sample_lines)])
                
                # Use csv.Sniffer to detect delimiter
                sniffer = csv.Sniffer()
                delimiter = sniffer.sniff(sample).delimiter
                return delimiter
        except Exception:
            # Default to comma
            return ','

    def leer_metadata_csv(filepath: str, default_delimiter="|", default_encoding="utf-8") -> CsvMetadata:
        base = obtener_metadata_base(filepath)
        filas = 0
        columnas = 0
        delimiter = default_delimiter
        encoding = default_encoding

        try:
            with open(filepath, 'r', encoding=default_encoding, newline='') as f:
                sample = f.read(2048)
                f.seek(0)

                # Detectar delimitador solo entre los comunes
                try:
                    dialect = csv.Sniffer().sniff(sample, delimiters=[',',';','|','\t'])
                    # Validar que el delimiter sea solo un carácter
                    if len(dialect.delimiter) == 1:
                        delimiter = dialect.delimiter
                    else:
                        delimiter = default_delimiter
                except csv.Error:
                    delimiter = default_delimiter

                reader = csv.reader(f, delimiter=delimiter)
                for row in reader:
                    filas += 1
                    if filas == 1:
                        columnas = len(row)

        except UnicodeDecodeError:
            encoding = "latin-1"
            with open(filepath, 'r', encoding=encoding, newline='') as f:
                reader = csv.reader(f, delimiter=default_delimiter)
                for row in reader:
                    filas += 1
                    if filas == 1:
                        columnas = len(row)

        return CsvMetadata(
            **base,
            filas=filas,
            columnas=columnas,
            delimitador=delimiter,
            encoding=encoding
        )
