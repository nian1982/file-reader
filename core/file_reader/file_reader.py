import os
import pandas as pd
from .csv_reader import CSVReader
from .excel_reader import ExcelReader
from .json_reader import JSONReader
from .interfaces import IFileReader


class FileReader:
    _readers_by_ext = {
        ".csv": CSVReader,
        ".xlsx": ExcelReader,
        ".xls": ExcelReader,
        ".json": JSONReader
    }

    _EXCEL_KWARGS = {"sheet_name", "header"}
    _CSV_KWARGS = {"header"}
    _JSON_KWARGS = set()

    def read(self, filepath: str, **kwargs) -> pd.DataFrame:
        ext = os.path.splitext(filepath)[1].lower()
        reader_class = self._readers_by_ext.get(ext)

        if not reader_class:
            reader_class = self._detect_reader_by_content(filepath)

        if not reader_class:
            raise ValueError(f"Archivo no soportado: {filepath}")

        reader: IFileReader = reader_class()

        filtered_kwargs = self._filter_kwargs(reader_class, kwargs)

        return reader.read(filepath, **filtered_kwargs)

    def _filter_kwargs(self, reader_class, kwargs):
        if reader_class is ExcelReader:
            allowed = self._EXCEL_KWARGS
        elif reader_class is CSVReader:
            allowed = self._CSV_KWARGS
        elif reader_class is JSONReader:
            allowed = self._JSON_KWARGS
        else:
            allowed = set()

        return {k: v for k, v in kwargs.items() if k in allowed}

    def _detect_reader_by_content(self, filepath: str):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                first_line = f.readline().strip()
                if first_line.startswith("{") or first_line.startswith("["):
                    return JSONReader
                elif "," in first_line or ";" in first_line:
                    return CSVReader
        except Exception:
            try:
                pd.read_excel(filepath, nrows=1)
                return ExcelReader
            except Exception:
                return None
        return None
