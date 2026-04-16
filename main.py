from fastapi import FastAPI
from datetime import datetime
import socket

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "🚀 FastAPI running inside Docker!",
        "time": str(datetime.now()),
        "container_id": socket.gethostname()
    }

@app.get("/health")
def health():
    return {"status": "OK"}