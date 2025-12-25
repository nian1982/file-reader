from dataclasses import dataclass
from typing import List, Optional

@dataclass
class DetectionResult:
    file_id: str
    sheet_name: Optional[str]
    header_row: int
    match_percent: float
    missing_columns: List[str]
