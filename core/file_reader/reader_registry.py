"""
Registry pattern for managing file readers.
"""
from typing import Dict, List, Type, Optional
from .interfaces import IFileReader


class ReaderRegistry:
    """
    Singleton registry for file readers.
    
    Manages the mapping between file extensions and their corresponding reader classes.
    Uses the registry pattern to allow dynamic registration and lookup of readers.
    """
    _instance: Optional['ReaderRegistry'] = None
    _readers: Dict[str, Type[IFileReader]] = {}
    
    def __new__(cls):
        """Ensure only one instance exists (Singleton pattern)."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    def get_instance(cls) -> 'ReaderRegistry':
        """Get the singleton instance of the registry."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def register(self, reader_class: Type[IFileReader], extensions: List[str]) -> None:
        """
        Register a reader class for one or more file extensions.
        
        Args:
            reader_class: The reader class to register
            extensions: List of file extensions (with or without leading dot)
        
        Example:
            registry.register(CSVReader, ['.csv', 'csv'])
        """
        for ext in extensions:
            # Normalize extension to lowercase with leading dot
            normalized_ext = ext if ext.startswith('.') else f'.{ext}'
            normalized_ext = normalized_ext.lower()
            self._readers[normalized_ext] = reader_class
    
    def get_reader(self, extension: str) -> Optional[Type[IFileReader]]:
        """
        Get the reader class for a given file extension.
        
        Args:
            extension: File extension (with or without leading dot)
            
        Returns:
            The reader class if found, None otherwise
        """
        # Normalize extension
        normalized_ext = extension if extension.startswith('.') else f'.{extension}'
        normalized_ext = normalized_ext.lower()
        return self._readers.get(normalized_ext)
    
    def is_supported(self, extension: str) -> bool:
        """
        Check if a file extension is supported.
        
        Args:
            extension: File extension to check
            
        Returns:
            True if supported, False otherwise
        """
        return self.get_reader(extension) is not None
    
    def list_supported_extensions(self) -> List[str]:
        """
        Get a list of all supported file extensions.
        
        Returns:
            List of supported extensions
        """
        return sorted(list(self._readers.keys()))
    
    def unregister(self, extension: str) -> None:
        """
        Unregister a reader for a given extension.
        
        Args:
            extension: File extension to unregister
        """
        normalized_ext = extension if extension.startswith('.') else f'.{extension}'
        normalized_ext = normalized_ext.lower()
        if normalized_ext in self._readers:
            del self._readers[normalized_ext]
    
    def clear(self) -> None:
        """Clear all registered readers. Useful for testing."""
        self._readers.clear()
