# Safety Equipment Detection Web Application

Detect helmets and safety vests using a production-ready FastAPI service backed by a fine-tuned YOLOv8 model. The project serves a responsive web UI for quick uploads and returns annotated images.

## Features
- FastAPI backend with a single `/detect/` endpoint for image uploads.
- YOLOv8 model loaded once at startup for low-latency inference.
- Frontend (HTML/CSS/JS) with drag-and-drop upload, preview, loading state, and inline annotated results.
- Configurable model path and thresholds via environment variables.
- Clean async flow, error handling, and ready-to-serve static assets.

## Project Structure
```
safety-detection-fastapi/
├── app/
│   ├── main.py              # FastAPI app, static mounting
│   ├── __init__.py
│   ├── core/
│   │   ├── config.py        # Settings (model path, thresholds)
│   │   └── model.py         # Singleton YOLO loader
│   ├── api/
│   │   ├── __init__.py
│   │   └── detect.py        # /detect/ endpoint
│   ├── services/
│   │   └── inference.py     # Inference and annotation pipeline
│   └── static/
│       ├── index.html       # Web UI
│       ├── style.css
│       └── script.js
├── weights/
│   └── best.pt              # Place your trained model here
├── requirements.txt
├── run.sh
├── .gitignore
└── README.md
```

## Model Integration
- Model path is configurable in `app/core/config.py` via `Settings.model_path`.
- The YOLO model is loaded once at startup using `get_model()` with `lru_cache`.
- Annotated images are produced with `result.plot()`, converted to PNG, and streamed back to the client.

## Prerequisites
- Python 3.10+
- Existing trained model at `/home/henok/Downloads/best.pt` (no training or downloads performed here).

## Setup
1. Copy the trained model into the repo:
   ```bash
   cp /home/henok/Downloads/best.pt weights/best.pt
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

## Running the API
- With the helper script:
  ```bash
  ./run.sh
  ```
- Or directly:
  ```bash
  uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
  ```

## Accessing the Web UI
- Open the browser at `http://localhost:8000/` for the upload interface.
- The frontend posts to `/detect/` and renders the annotated image.

## API
- `POST /detect/`
  - Content-Type: `multipart/form-data`
  - Field: `file` (image)
  - Response: `image/png` annotated image
- Interactive docs: `http://localhost:8000/docs`

## Configuration
- Environment variables (override defaults):
  - `MODEL_PATH` – path to `best.pt`
  - `CONF_THRESHOLD` – confidence threshold (default 0.25)
  - `IOU_THRESHOLD` – IoU threshold (default 0.45)

## Screenshots
_Add screenshots of the upload and annotated result screens here._

## Future Improvements
- Add bounding-box metadata JSON alongside the annotated image.
- Add streaming video/RTSP endpoint with WebSocket updates.
- Integrate user auth and request logging/auditing.
- Add unit tests and minimal smoke tests for inference.
- Containerize with a slim GPU-aware image for deployment.

## Troubleshooting
- Ensure `weights/best.pt` exists; otherwise `/detect/` returns a 500 with a model-not-found message.
- Large images: resize client-side before upload to reduce latency.
- If you change the model path, update `MODEL_PATH` env var or `app/core/config.py` default.

## GitHub Setup Commands
```bash
cd safety-detection-fastapi

# Initialize repository and ignore files
git init
printf "# Byte-compiled\n__pycache__/\n*.py[cod]\n*$py.class\n\n# Envs\n.venv/\n.env\n\n# Packages\nbuild/\ndist/\n*.egg-info/\n.eggs/\n\n# IDE\n.vscode/\n.idea/\n\n# Data\nweights/*.pt\nuploads/\n" > .gitignore

# Stage and commit
git add .
git commit -m "Initial commit: safety detection app"

git branch -M main

git remote add origin git@github.com:your-user/safety-detection-fastapi.git

git push -u origin main
```
