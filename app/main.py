from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.api.detect import router as detect_router
from app.core.model import get_model

app = FastAPI(title="Safety Equipment Detection", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=static_dir), name="static")
app.include_router(detect_router)


@app.on_event("startup")
async def load_model_on_startup():
    get_model()


@app.get("/", response_class=FileResponse, include_in_schema=False)
async def index():
    return FileResponse(static_dir / "index.html")
