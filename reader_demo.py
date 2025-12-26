#!/usr/bin/env python
"""
Standalone script to verify the file reader.
Usage: python reader_demo.py <filepath> [options]
"""
import sys
import json
import argparse
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from core.file_reader import FileReader


def main():
    parser = argparse.ArgumentParser(description='Verify file reader with various formats')
    
    parser.add_argument('filepath', help='Path to file to read')
    parser.add_argument('--format', choices=['auto', 'json', 'table', 'raw'], default='auto',
                        help='Output format')
    parser.add_argument('--head', type=int, help='Show only first N rows')
    parser.add_argument('--info', action='store_true', help='Show only metadata')
    parser.add_argument('--chunksize', type=int, help='Read in chunks')
    
    # Format-specific options
    parser.add_argument('--sheet-name', help='Excel: sheet name')
    parser.add_argument('--as-dataframe', action='store_true', help='JSON: convert to DataFrame')
    parser.add_argument('--as-lines', action='store_true', help='TXT: return as lines')
    parser.add_argument('--xpath', help='XML: XPath expression')
    parser.add_argument('--columns', nargs='+', help='Parquet: columns to read')
    
    args = parser.parse_args()
    
    # Create reader
    reader = FileReader()
    
    # Check support
    if not reader.is_supported(args.filepath):
        print(f"❌ Unsupported format")
        print(f"Supported: {', '.join(reader.get_supported_formats())}")
        return 1
    
    # Prepare kwargs
    kwargs = {}
    if args.sheet_name:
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
        if args.chunksize:
            # Chunked reading
            print(f"📖 Reading in chunks of {args.chunksize}...")
            for i, chunk in enumerate(reader.read_chunked(args.filepath, args.chunksize, **kwargs), 1):
                print(f"\n--- Chunk {i} ---")
                if chunk.is_dataframe():
                    print(chunk.data.head(10))
        else:
            # Regular reading
            result = reader.read(args.filepath, **kwargs)
            
            print(f"📄 File type: {result.file_type}")
            print(f"📊 Metadata: {json.dumps(result.metadata, indent=2, default=str)}")
            
            if args.info:
                print(f"ℹ️  Size info: {json.dumps(result.get_size_info(), indent=2)}")
                return 0
            
            print("\n" + "="*80)
            print("DATA:")
            print("="*80 + "\n")
            
            # Display data
            if result.is_dataframe():
                if args.head:
                    print(result.data.head(args.head))
                else:
                    print(result.data)
            elif result.is_dict() or result.is_list():
                print(json.dumps(result.data, indent=2, default=str))
            elif result.is_string():
                if args.head:
                    lines = result.data.split('\n')[:args.head]
                    print('\n'.join(lines))
                else:
                    print(result.data)
            
            print("\n" + "="*80)
            print(f"✅ Size info: {json.dumps(result.get_size_info(), indent=2, default=str)}")
        
        return 0
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
