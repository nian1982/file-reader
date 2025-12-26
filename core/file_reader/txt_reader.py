"""
Plain text file reader.
"""
import os
import chardet
from typing import Union, List
from .interfaces import IFileReader
from .result_models import FileReaderResult


class TXTReader(IFileReader):
    """
    Reader for plain text files.
    
    Returns content as string or list of lines.
    Automatically detects encoding.
    """
    
    def read(self, filepath: str, as_lines: bool = False, **kwargs) -> FileReaderResult:
        """
        Read a text file.
        
        Args:
            filepath: Path to the text file
            as_lines: If True, return list of lines; if False, return full content
            **kwargs: Additional arguments (encoding, errors, etc.)
            
        Returns:
            FileReaderResult containing string or list of strings
        """
        # Detect encoding if not specified
        encoding = kwargs.get('encoding') or self._detect_encoding(filepath)
        errors = kwargs.get('errors', 'replace')
        
        with open(filepath, 'r', encoding=encoding, errors=errors) as f:
            if as_lines:
                data = f.readlines()
                # Strip newlines if requested
                if kwargs.get('strip_newlines', True):
                    data = [line.rstrip('\n\r') for line in data]
            else:
                data = f.read()
        
        metadata = {
            'file_size': os.path.getsize(filepath),
            'encoding': encoding,
            'as_lines': as_lines
        }
        
        if as_lines:
            metadata['line_count'] = len(data)
        else:
            metadata['length'] = len(data)
            metadata['line_count'] = data.count('\n') + 1
        
        return FileReaderResult(
            data=data,
            file_type='txt',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """Text reader supports line-by-line reading."""
        return True
    
    def _detect_encoding(self, filepath: str, sample_size: int = 10000) -> str:
        """
        Detect the encoding of a text file.
        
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
