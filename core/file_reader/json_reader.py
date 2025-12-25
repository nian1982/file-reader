import pandas as pd
from .interfaces import IFileReader

class JSONReader(IFileReader):
    def read(self, filepath: str, **kwargs) -> pd.DataFrame:
        return pd.read_json(filepath, **kwargs)
