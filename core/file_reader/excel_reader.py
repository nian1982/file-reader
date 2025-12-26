"""
Excel file reader with multi-sheet support.
"""
import os
import pandas as pd
from typing import Optional, Union, List
from .interfaces import IFileReader
from .result_models import FileReaderResult
from core.metadata.excel import ExcelMetadata
from core.utils.filesystem import obtener_metadata_base
from openpyxl import load_workbook
from pathlib import Path
import json


class ExcelReader(IFileReader):
    """
    Reader for Excel files (.xlsx, .xls) with multi-sheet support.
    
    Supports reading specific sheets or all sheets at once.
    """
    
    def read(self, filepath: str, sheet_name: Union[str, int, List, None] = 0, 
             chunksize: Optional[int] = None, **kwargs) -> FileReaderResult:
        """
        Read an Excel file.
        
        Args:
            filepath: Path to the Excel file
            sheet_name: Sheet name(s) to read. Can be:
                - int: Sheet index (0-based)
                - str: Sheet name
                - list: List of sheet names/indices
                - None: Read all sheets
            chunksize: Number of rows per chunk (for large files)
            **kwargs: Additional arguments passed to pd.read_excel
            
        Returns:
            FileReaderResult containing DataFrame or dict of DataFrames
        """
        # For large files, use read-only mode
        if chunksize:
            kwargs['engine'] = 'openpyxl'
            # Note: pandas doesn't support chunksize for Excel natively
            # We'll read the full file but could implement custom chunking if needed
        
        # Read the file
        data = pd.read_excel(filepath, sheet_name=sheet_name, **kwargs)
        
        metadata = {
            'file_size': os.path.getsize(filepath),
            'file_extension': os.path.splitext(filepath)[1],
            'chunked': False  # Excel chunking not fully supported
        }
        
        # Add metadata based on result type
        if isinstance(data, pd.DataFrame):
            metadata['rows'] = len(data)
            metadata['columns'] = len(data.columns)
            metadata['sheet_name'] = sheet_name if isinstance(sheet_name, (str, int)) else 'default'
        elif isinstance(data, dict):
            metadata['sheets'] = list(data.keys())
            metadata['sheet_count'] = len(data)
        
        return FileReaderResult(
            data=data,
            file_type='excel',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """Excel reader has limited chunking support."""
        return False  # Native pandas Excel reading doesn't support chunking well
    
    def list_sheets(self, filepath: str) -> List[str]:
        """
        List all sheet names in an Excel file.
        
        Args:
            filepath: Path to the Excel file
            
        Returns:
            List of sheet names
        """
        excel_file = pd.ExcelFile(filepath)
        return excel_file.sheet_names


    def leer_metadata_excel(filepath: str) -> ExcelMetadata:
        base = obtener_metadata_base(filepath)
        wb = load_workbook(filepath, read_only=True)

        filas = {}
        columnas = {}

        for ws in wb.worksheets:
            filas[ws.title] = ws.max_row
            columnas[ws.title] = ws.max_column

        # Crear ExcelMetadata
        metadata = ExcelMetadata(
            **base,
            hojas=wb.sheetnames,
            cantidad_hojas=len(wb.sheetnames),
            hoja_activa=wb.active.title,
            filas_por_hoja=filas,
            columnas_por_hoja=columnas,
        )
        return metadata

    