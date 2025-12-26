"""
Models for file reader results and metadata.
"""
from dataclasses import dataclass, field
from typing import Union, Any
import pandas as pd


@dataclass
class FileReaderResult:
    """
    Encapsulates the result of a file read operation.
    
    Attributes:
        data: The actual data read from the file. Can be:
            - pd.DataFrame for tabular data (CSV, Excel, Parquet)
            - dict for structured data (JSON, XML, YAML)
            - list for array data (JSON arrays, YAML sequences)
            - str for text data (TXT files)
        file_type: The type/extension of the file read
        metadata: Additional information about the read operation
    """
    data: Union[pd.DataFrame, dict, list, str]
    file_type: str
    metadata: dict = field(default_factory=dict)
    
    def is_dataframe(self) -> bool:
        """Check if the result contains a DataFrame."""
        return isinstance(self.data, pd.DataFrame)
    
    def is_dict(self) -> bool:
        """Check if the result contains a dictionary."""
        return isinstance(self.data, dict)
    
    def is_list(self) -> bool:
        """Check if the result contains a list."""
        return isinstance(self.data, list)
    
    def is_string(self) -> bool:
        """Check if the result contains a string."""
        return isinstance(self.data, str)
    
    def get_size_info(self) -> dict:
        """Get size information about the data."""
        if self.is_dataframe():
            return {
                "rows": len(self.data),
                "columns": len(self.data.columns),
                "memory_usage": self.data.memory_usage(deep=True).sum()
            }
        elif self.is_dict():
            return {"keys": len(self.data)}
        elif self.is_list():
            return {"items": len(self.data)}
        elif self.is_string():
            return {"length": len(self.data), "lines": self.data.count('\n') + 1}
        return {}
