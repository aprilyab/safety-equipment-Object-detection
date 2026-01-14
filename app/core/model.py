from functools import lru_cache
from pathlib import Path
from ultralytics import YOLO
from .config import settings


@lru_cache(maxsize=1)
def get_model() -> YOLO:
    model_path: Path = settings.model_path
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at {model_path}")
    return YOLO(str(model_path))
