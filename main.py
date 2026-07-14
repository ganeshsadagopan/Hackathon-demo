import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = os.getenv("API_KEY")


@app.get("/")
def serve_frontend():
    return FileResponse("index.html")


@app.get("/api/data")
def get_data():
    return {
        "status": "success",
        "message": "Hello from FastAPI backend!",
        "data": {
            "items": ["Item A", "Item B", "Item C"],
            "count": 3,
            "api_key_loaded": API_KEY is not None,
        },
    }


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "environment": "azure-ready"}
