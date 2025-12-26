"""
Base interface for file readers.
"""
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .result_models import FileReaderResult


class IFileReader(ABC):
    """
    Abstract base class for all file readers.
    
    All concrete readers must implement the read method and indicate
    whether they support chunked reading for large files.
    """
    
    @abstractmethod
    def read(self, filepath: str, **kwargs) -> 'FileReaderResult':
        """
        Read a file and return the result.
        
        Args:
            filepath: Path to the file to read
            **kwargs: Additional reader-specific arguments
            
        Returns:
            FileReaderResult containing the data and metadata
        """
        pass
    
    @abstractmethod
    def supports_chunking(self) -> bool:
        """
        Indicate whether this reader supports chunked reading.
        
        Returns:
            True if chunking is supported, False otherwise
        """
        pass
