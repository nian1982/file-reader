class StructureMatcher:

    @staticmethod
    def match(df, expected_headers: list[str]) -> tuple[float, list[str]]:
        df_columns = [str(c).upper().strip() for c in df.columns]
        expected = [c.upper().strip() for c in expected_headers]

        found = [c for c in expected if c in df_columns]
        missing = list(set(expected) - set(found))

        percent = (len(found) / len(expected)) * 100
        return percent, missing
