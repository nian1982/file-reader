import pandas as pd
from .interfaces import IFileReader

class ExcelReader(IFileReader):
    def read(self, filepath: str, **kwargs) -> pd.DataFrame:
        return pd.read_excel(filepath, **kwargs)
