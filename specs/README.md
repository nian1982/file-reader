# File Reader Specifications

This directory contains specifications (tests) for the file reader module.

## Running Specifications

To run all specifications:

```bash
# Run all specs
pytest specs/ -v

# Run specific reader specs
pytest specs/spec_csv_reader.py -v
pytest specs/spec_excel_reader.py -v
pytest specs/spec_json_reader.py -v

# Run with coverage
pytest specs/ --cov=core.file_reader --cov-report=html

# Run integration specs only
pytest specs/spec_file_reader_integration.py -v
```

## Specification Files

- `confspec.py` - Pytest configuration and fixtures
- `spec_csv_reader.py` - CSV reader specifications
- `spec_excel_reader.py` - Excel reader specifications
- `spec_json_reader.py` - JSON reader specifications
- `spec_xml_reader.py` - XML reader specifications
- `spec_txt_reader.py` - Text reader specifications
- `spec_yaml_reader.py` - YAML reader specifications
- `spec_parquet_reader.py` - Parquet reader specifications
- `spec_file_reader_integration.py` - Integration specifications

## Coverage

The specifications cover:

- ✅ Basic file reading for all formats
- ✅ Format-specific features (XPath, multi-sheet, etc.)
- ✅ Chunked reading for large files
- ✅ Automatic encoding detection
- ✅ Automatic delimiter detection
- ✅ Metadata extraction
- ✅ Error handling
- ✅ Content-based format detection
- ✅ Registry pattern functionality
