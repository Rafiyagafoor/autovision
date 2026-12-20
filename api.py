# small REST API for mobile clients
# run: uvicorn api:app --port 8000
# POST /predict (form field "file"), GET /labels
from fastapi import FastAPI, File, HTTPException, UploadFile

from labels import ALL_LABELS
from quality import check_quality
from engine import predict
from recognizer import prepare_image

app = FastAPI(title="AutoVision AI API")


@app.get("/labels")
def labels():
    return ALL_LABELS


@app.post("/predict")
async def predict_endpoint(file: UploadFile = File(...)):
    data = await file.read()
    if len(data) > 10 * 1024 * 1024:
        raise HTTPException(413, "Image too large (max 10 MB).")
    try:
        _, img = prepare_image(data)
    except ValueError as e:
        raise HTTPException(400, str(e))
    try:
        result = predict(data)
    except Exception as e:
        raise HTTPException(503, f"Recognition service unavailable: {e}")
    result["quality_warnings"] = check_quality(img)
    return result
