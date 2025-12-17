from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import numpy as np
from PIL import Image
import tensorflow as tf
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# LOAD MODEL SECARA AMAN

MODEL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../model/model.h5"))
print("Mencoba load model dari:", MODEL_PATH)

model = None
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print("MODEL BERHASIL DI-LOAD!")
except Exception as e:
    print("GAGAL LOAD MODEL:", e)

# Labels
labels = ["cardboard", "glass", "metal", "paper", "plastic", "trash"]

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    if model is None:
        return {"error": "Model tidak berhasil di-load"}

    img = Image.open(file.file).convert("RGB")
    img = img.resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)

    pred = model.predict(img)
    idx = np.argmax(pred)
    confidence = float(np.max(pred))

    return {
        "label": labels[idx],
        "confidence": round(confidence * 100, 2)
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
