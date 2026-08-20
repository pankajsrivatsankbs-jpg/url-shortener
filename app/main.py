from fastapi import FastAPI

from app.routers.urls import router as url_router


app = FastAPI(
    title="URL Shortener API",
    description="A simple URL shortener API built with FastAPI and PostgreSQL.",
    version="1.0.0",
)
@app.get("/health")
async def health_check():
    return {"status": "ok"}

app.include_router(url_router)


