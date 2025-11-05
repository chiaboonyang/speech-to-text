from contextlib import asynccontextmanager
from fastapi import FastAPI, File, Request, UploadFile

import io
import librosa
import torch
import transformers

device = "cuda:0" if torch.cuda.is_available() else "cpu"

@asynccontextmanager
async def lifespan(app: FastAPI):
    transformers_pipeline = transformers.pipeline(
        "automatic-speech-recognition",
        model="openai/whisper-tiny",
        device=device
    )
    app.state.transformers_pipeline = transformers_pipeline
    yield
    app.state.transformers_pipeline = None

app = FastAPI(lifespan=lifespan)

@app.post("/speech-to-text")
async def speech_to_text(request: Request, wav: UploadFile = File(...)):
    y, _ = librosa.load(io.BytesIO(await wav.read()), sr=16000, mono=True)
    return request.app.state.transformers_pipeline(y)["text"]