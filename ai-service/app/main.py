from fastapi import FastAPI
from app.routes.transcript_routes import router as transcript_router

app = FastAPI()

app.include_router(transcript_router)

@app.get("/health")
def health_check():
    return {"status": "AI service running"}