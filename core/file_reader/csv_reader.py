import pandas as pd
from .interfaces import IFileReader

class CSVReader(IFileReader):
    def read(self, filepath: str, **kwargs) -> pd.DataFrame:
        return pd.read_csv(filepath, **kwargs)
