from abc import ABC, abstractmethod
import pandas as pd

class IFileReader(ABC):
    @abstractmethod
    def read(self, filepath: str, **kwargs) -> pd.DataFrame: ...
