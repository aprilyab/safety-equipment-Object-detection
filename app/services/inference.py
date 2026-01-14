import io
import numpy as np
from PIL import Image
from app.core.model import get_model
from app.core.config import settings


async def run_inference(image_bytes: bytes) -> bytes:
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    frame = np.array(image)
    model = get_model()
    results = model.predict(
        source=frame,
        conf=settings.conf_threshold,
        iou=settings.iou_threshold,
        verbose=False,
    )
    if not results:
        raise RuntimeError("No inference results returned.")
    annotated_bgr = results[0].plot()
    annotated_rgb = annotated_bgr[:, :, ::-1]
    annotated_image = Image.fromarray(annotated_rgb)
    buffer = io.BytesIO()
    annotated_image.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer.getvalue()
