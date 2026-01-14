import io
import mimetypes
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from app.services.inference import run_inference

router = APIRouter(prefix="/detect", tags=["detect"])


@router.post("/", summary="Detect safety equipment")
async def detect(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded.")
    content_type = (file.content_type or "").lower()
    if not content_type.startswith("image/"):
        guessed, _ = mimetypes.guess_type(file.filename)
        if not (guessed or "").startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image.")
    payload = await file.read()
    if not payload:
        raise HTTPException(status_code=400, detail="Empty file.")
    try:
        annotated = await run_inference(payload)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Inference failed.") from exc
    return StreamingResponse(io.BytesIO(annotated), media_type="image/jpeg")
