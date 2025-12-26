"""
Command to read and display file contents.
"""
import json
from argparse import ArgumentParser, Namespace
from core.file_reader import FileReader
from core.logging.logger_instance import logger


def setup(subparsers):
    """Setup the read-file command."""
    parser: ArgumentParser = subparsers.add_parser(
        'read-file',
        help='Read and display contents of various file formats'
    )
    
    parser.add_argument(
        'filepath',
        type=str,
        help='Path to the file to read'
    )
    
    parser.add_argument(
        '--format',
        type=str,
        choices=['auto', 'json', 'table', 'raw'],
        default='auto',
        help='Output format (default: auto)'
    )
    
    parser.add_argument(
        '--chunksize',
        type=int,
        default=None,
        help='Read file in chunks of specified size (for large files)'
    )
    
    parser.add_argument(
        '--head',
        type=int,
        default=None,
        help='Show only first N rows (for DataFrames)'
    )
    
    parser.add_argument(
        '--info',
        action='store_true',
        help='Show file information and metadata only'
    )
    
    # Reader-specific options
    parser.add_argument(
        '--sheet-name',
        type=str,
        default=None,
        help='Excel: Sheet name or index to read'
    )
    
    parser.add_argument(
        '--as-dataframe',
        action='store_true',
        help='JSON: Convert to DataFrame if possible'
    )
    
    parser.add_argument(
        '--as-lines',
        action='store_true',
        help='TXT: Return as list of lines'
    )
    
    parser.add_argument(
        '--xpath',
        type=str,
        default=None,
        help='XML: XPath expression to select elements'
    )
    
    parser.add_argument(
        '--columns',
        type=str,
        nargs='+',
        default=None,
        help='Parquet: Columns to read'
    )
    
    parser.set_defaults(func=execute)


def execute(args: Namespace):
    """Execute the read-file command."""
    logger.info(f"Reading file: {args.filepath}")
    
    # Create file reader
    reader = FileReader()
    
    # Check if format is supported
    if not reader.is_supported(args.filepath):
        logger.error(f"Unsupported file format")
        logger.info(f"Supported formats: {', '.join(reader.get_supported_formats())}")
        return
    
    # Prepare reader-specific kwargs
    kwargs = {}
    
    if args.sheet_name is not None:
        kwargs['sheet_name'] = args.sheet_name
    
    if args.as_dataframe:
        kwargs['as_dataframe'] = True
    
    if args.as_lines:
        kwargs['as_lines'] = True
    
    if args.xpath:
        kwargs['xpath'] = args.xpath
    
    if args.columns:
        kwargs['columns'] = args.columns
    
    try:
        # Read file
        if args.chunksize:
            # Chunked reading
            logger.info(f"Reading in chunks of {args.chunksize} rows")
            chunk_count = 0
            total_rows = 0
            
            for chunk_result in reader.read_chunked(args.filepath, args.chunksize, **kwargs):
                chunk_count += 1
                
                if chunk_result.is_dataframe():
                    rows = len(chunk_result.data)
                    total_rows += rows
                    logger.info(f"Chunk {chunk_count}: {rows} rows")
                    
                    if args.format != 'json' and chunk_count == 1:
                        # Show first chunk
                        print(chunk_result.data.head(args.head or 10))
                
            logger.info(f"Total chunks: {chunk_count}, Total rows: {total_rows}")
        else:
            # Regular reading
            result = reader.read(args.filepath, **kwargs)
            
            # Display metadata
            logger.info(f"File type: {result.file_type}")
            logger.info(f"Metadata: {json.dumps(result.metadata, indent=2, default=str)}")
            
            if args.info:
                # Show only info
                size_info = result.get_size_info()
                logger.info(f"Size info: {json.dumps(size_info, indent=2)}")
                return
            
            # Display data based on format
            if args.format == 'json' or (args.format == 'auto' and result.is_dict()):
                # JSON output
                if result.is_dataframe():
                    print(result.data.to_json(orient='records', indent=2))
                else:
                    print(json.dumps(result.data, indent=2, default=str))
            
            elif args.format == 'table' or (args.format == 'auto' and result.is_dataframe()):
                # Table output
                if result.is_dataframe():
                    if args.head:
                        print(result.data.head(args.head))
                    else:
                        print(result.data)
                else:
                    logger.warning("Data is not a DataFrame, showing as JSON")
                    print(json.dumps(result.data, indent=2, default=str))
            
            elif args.format == 'raw' or args.format == 'auto':
                # Raw output
                if result.is_string():
                    if args.head:
                        lines = result.data.split('\n')[:args.head]
                        print('\n'.join(lines))
                    else:
                        print(result.data)
                elif result.is_list():
                    for i, item in enumerate(result.data[:args.head] if args.head else result.data):
                        print(f"[{i}] {item}")
                else:
                    print(json.dumps(result.data, indent=2, default=str))
            
            # Show size info
            size_info = result.get_size_info()
            logger.info(f"Size info: {json.dumps(size_info, indent=2)}")
            
    except Exception as e:
        logger.error(f"Error reading file: {e}")
        raise
