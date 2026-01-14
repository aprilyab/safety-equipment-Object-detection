import io
import numpy as np
import cv2
from PIL import Image
from app.core.model import get_model
from app.core.config import settings


async def run_inference(image_bytes: bytes) -> bytes:
    # Decode bytes -> OpenCV BGR frame to avoid color-space pitfalls
    nparr = np.frombuffer(image_bytes, np.uint8)
    frame_bgr = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if frame_bgr is None:
        raise RuntimeError("Failed to decode image.")

    model = get_model()
    results = model.predict(
        source=frame_bgr,
        conf=settings.conf_threshold,
        iou=settings.iou_threshold,
        verbose=False,
    )
    if not results:
        raise RuntimeError("No inference results returned.")
    # YOLO .plot() returns BGR; convert to RGB and encode as PNG via PIL
    annotated_bgr = results[0].plot()
    annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)
    annotated_image = Image.fromarray(annotated_rgb)
    buffer = io.BytesIO()
    annotated_image.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer.getvalue()
