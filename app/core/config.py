from pathlib import Path
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    model_path: Path = Field(default=Path(__file__).resolve().parent.parent.parent / "weights" / "best.pt")
    conf_threshold: float = Field(default=0.25, ge=0.0, le=1.0)
    iou_threshold: float = Field(default=0.45, ge=0.0, le=1.0)

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
