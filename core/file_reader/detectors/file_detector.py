import json
import pandas as pd
from pathlib import Path

from core.file_reader.detectors.structure_matcher import StructureMatcher
from core.file_reader.models.detection_result import DetectionResult


class FileDetector:

    def __init__(self, config_path: str):
        with open(config_path, "r", encoding="utf-8") as f:
            self.structures = json.load(f)

    def detect(self, filepath: str) -> DetectionResult | None:
        path = Path(filepath)
        is_excel = path.suffix.lower() in (".xls", ".xlsx")

        sheets = [None]
        if is_excel:
            sheets = pd.ExcelFile(filepath).sheet_names

        for sheet in sheets:
            for header_row in range(0, 30):  # filas candidatas
                try:
                    df = self._read_preview(filepath, sheet, header_row, is_excel)
                    df.columns = [str(c).upper().strip() for c in df.columns]

                    for file_id, cfg in self.structures.items():
                        expected = cfg["expected_headers"]
                        min_match = cfg.get("min_match_percent", 100)

                        percent, missing = StructureMatcher.match(df, expected)

                        if percent >= min_match:
                            return DetectionResult(
                                file_id=file_id,
                                sheet_name=sheet,
                                header_row=header_row,
                                match_percent=percent,
                                missing_columns=missing
                            )
                except Exception:
                    continue

        return None

    def _read_preview(self, filepath, sheet, header, is_excel):
        if is_excel:
            return pd.read_excel(
                filepath,
                sheet_name=sheet,
                header=header,
                nrows=5
            )
        return pd.read_csv(
            filepath,
            header=header,
            nrows=5
        )
