import os, tempfile, subprocess
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI(title="Audio Video Analyzer", version="0.1.0")
MAX_BYTES = 100 * 1024 * 1024
ALLOWED = {".mp3", ".wav", ".m4a", ".mp4", ".mov", ".webm", ".mpeg", ".mpga"}

@app.get("/")
def home():
    return {"name": "Audio Video Analyzer", "status": "running"}

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED:
        raise HTTPException(415, "Format belum didukung.")
    data = await file.read()
    if not data:
        raise HTTPException(400, "File kosong.")
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "File melewati batas 100 MB.")
    with tempfile.TemporaryDirectory() as td:
        source = Path(td) / ("source" + suffix)
        audio = Path(td) / "audio.wav"
        source.write_bytes(data)
        p = subprocess.run(
            ["ffmpeg", "-y", "-i", str(source), "-vn", "-ac", "1", "-ar", "16000", str(audio)],
            capture_output=True
        )
        if p.returncode:
            raise HTTPException(422, "File gagal dibaca atau audio tidak bisa diekstrak.")
        return {
            "filename": file.filename,
            "status": "audio_extracted",
            "transcription": None,
            "note": "Starter ini baru menerima media dan mengekstrak audio. Transkripsi, beat detection, SFX, analisis visual, dan MCP belum diaktifkan."
        }
