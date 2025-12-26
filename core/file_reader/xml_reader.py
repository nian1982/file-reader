"""
XML file reader with XPath support.
"""
import os
from typing import Optional
from lxml import etree
from .interfaces import IFileReader
from .result_models import FileReaderResult


class XMLReader(IFileReader):
    """
    Reader for XML files.
    
    Parses XML to a dictionary structure.
    Supports XPath queries for selective reading.
    """
    
    def read(self, filepath: str, xpath: Optional[str] = None, **kwargs) -> FileReaderResult:
        """
        Read an XML file.
        
        Args:
            filepath: Path to the XML file
            xpath: Optional XPath expression to select specific elements
            **kwargs: Additional parsing options
            
        Returns:
            FileReaderResult containing dict representation of XML
        """
        # Parse the XML file
        tree = etree.parse(filepath)
        root = tree.getroot()
        
        # Apply XPath if specified
        if xpath:
            elements = root.xpath(xpath)
            if len(elements) == 1:
                data = self._element_to_dict(elements[0])
            else:
                data = [self._element_to_dict(elem) for elem in elements]
        else:
            data = self._element_to_dict(root)
        
        metadata = {
            'file_size': os.path.getsize(filepath),
            'root_tag': root.tag,
            'xpath': xpath,
            'encoding': tree.docinfo.encoding if tree.docinfo else 'utf-8'
        }
        
        return FileReaderResult(
            data=data,
            file_type='xml',
            metadata=metadata
        )
    
    def supports_chunking(self) -> bool:
        """XML reader doesn't support chunking."""
        return False
    
    def _element_to_dict(self, element) -> dict:
        """
        Convert an XML element to a dictionary.
        
        Args:
            element: lxml Element object
            
        Returns:
            Dictionary representation of the element
        """
        result = {}
        
        # Add attributes
        if element.attrib:
            result['@attributes'] = dict(element.attrib)
        
        # Add text content
        if element.text and element.text.strip():
            result['#text'] = element.text.strip()
        
        # Add child elements
        children = {}
        for child in element:
            child_data = self._element_to_dict(child)
            tag = child.tag
            
            # Handle multiple children with same tag
            if tag in children:
                if not isinstance(children[tag], list):
                    children[tag] = [children[tag]]
                children[tag].append(child_data)
            else:
                children[tag] = child_data
        
        result.update(children)
        
        # If only text content, return just the text
        if len(result) == 1 and '#text' in result:
            return result['#text']
        
        return result
