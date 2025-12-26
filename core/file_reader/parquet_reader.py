"""
Parquet file reader.
"""
import os
import pandas as pd
from typing import Optional, List
from .interfaces import IFileReader
from .result_models import FileReaderResult


class ParquetReader(IFileReader):
    """
    Reader for Parquet files.
    
    Parquet is a columnar storage format that is highly efficient
    for large datasets. Supports column selection and filtering.
    """
    
    def read(self, filepath: str, columns: Optional[List[str]] = None, 
             filters: Optional[List] = None, **kwargs) -> FileReaderResult:
        """
        Read a Parquet file.
        
        Args:
            filepath: Path to the Parquet file
            columns: List of column names to read (None = all columns)
            filters: List of filters to apply (PyArrow filter format)
            **kwargs: Additional arguments passed to pd.read_parquet
            
        Returns:
            FileReaderResult containing DataFrame
        """
        # Read parquet file with optional column selection and filters
        data = pd.read_parquet(
            filepath,
            columns=columns,
            filters=filters,
            engine='pyarrow',
            **kwargs
        )
        
        metadata = {
            'file_size': os.path.getsize(filepath),
            'rows': len(data),
            'columns': len(data.columns),
            'column_names': list(data.columns),
            'selected_columns': columns,
            'filters_applied': filters is not None
        }
        
        return FileReaderResult(
            data=data,
            file_type='parquet',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """Parquet reader supports chunking through column selection."""
        return True  # Can read in chunks by selecting columns
