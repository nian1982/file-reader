from cli.registry import command_registry
from core.logging.logger_instance import logger
from core.file_reader.file_reader import FileReader
from core.file_reader.detectors.file_detector import FileDetector
from app.config.config import MATRIZ_FILES


@command_registry.register(
    "matriz",
    help_text="Monitoreo y generación de matriz",
    has_file=True
)
def matriz(args):
    """
    Modo 1: python main.py matriz archivo.csv
    Modo 2: python main.py matriz
    """

    files = [args.file] if args.file else MATRIZ_FILES

    logger.info(f"Procesando {len(files)} archivo(s)")

    for filepath in files:
        logger.info(f"Procesando archivo: {filepath}")
        execute(filepath)


def execute(filepath: str):
    detector = FileDetector("app/config/file_structures.json")
    detection = detector.detect(filepath)

    if not detection:
        raise ValueError(f"No se pudo identificar el archivo: {filepath}")

    if detection.match_percent < 100:
        logger.warning(
            f"{filepath} - Match parcial ({detection.match_percent:.2f}%) "
            f"Faltan columnas: {detection.missing_columns}"
        )

    reader = FileReader()
    df = reader.read(
        filepath,
        sheet_name=detection.sheet_name,
        header=detection.header_row
    )

    logger.info(
        f"{filepath} → OK ({len(df)} registros)"
    )

    return df
