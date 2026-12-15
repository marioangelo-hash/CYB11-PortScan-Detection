"""K-05 Error Logger. Catat alasan invalid tanpa menghentikan proses."""
import logging
from pathlib import Path
from typing import Optional


def get_logger(path: str = "data/error.log") -> logging.Logger:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("k05")
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = logging.FileHandler(path, encoding="utf-8")
        handler.setFormatter(
            logging.Formatter("%(asctime)s | line=%(line_number)s | %(message)s"))
        logger.addHandler(handler)
    return logger


def log_invalid_line(line_number: int, message: str,
                     logger: Optional[logging.Logger] = None) -> None:
    lg = logger or get_logger()
    lg.info("invalid", extra={"line_number": line_number})
    lg.info(message, extra={"line_number": line_number})