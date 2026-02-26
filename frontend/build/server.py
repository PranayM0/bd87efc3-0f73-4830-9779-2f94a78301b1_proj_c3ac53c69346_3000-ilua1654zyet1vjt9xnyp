from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from datetime import datetime

app = FastAPI(title="Sandbox Control API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "service": "Sandbox Control API",
        "status": "running",
        "endpoints": {
            "status": "/status",
            "health": "/health"
        }
    }

@app.get("/status")
def status():
    return {
        "status":    "ready",
        "type":      "meme-coin-landing-page",
        "files":     os.listdir("/home/user/project"),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }
