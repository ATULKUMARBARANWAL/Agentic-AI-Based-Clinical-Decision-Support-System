
from fastapi import FastAPI

app = FastAPI(
    title="Agentic CDSS API",
    description="Agentic AI Based Clinical Decision Support System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Agentic CDSS API",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "Agentic CDSS"
    }
