from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from backend.routes.chat import router as chat_router

app = FastAPI(title="Aenhance", version="1.0.0")

app.mount(
    "/static",
    StaticFiles(directory=Path(__file__).parent.parent / "frontend/static"),
    name="static"
)

app.include_router(chat_router, prefix="/api")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/")
async def root():
    return FileResponse(
        Path(__file__).parent.parent / "frontend/templates/index.html"
    )