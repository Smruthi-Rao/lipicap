from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os

from .captions_pipeline import CaptionPipeline
from .utils.language_codes import SUPPORTED_LANGUAGES


class Health(BaseModel):
    status: str


def create_app() -> FastAPI:
    app = FastAPI(title="Real-time Multilingual Captions", version="0.1.0")

    allow_origins = os.getenv("ALLOW_ORIGINS", "*")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[o.strip() for o in allow_origins.split(",")],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    pipeline = CaptionPipeline()

    @app.get("/health")
    async def health() -> Health:
        return Health(status="ok")

    @app.get("/languages")
    async def languages():
        return JSONResponse(SUPPORTED_LANGUAGES)

    @app.websocket("/ws")
    async def websocket_endpoint(websocket: WebSocket):
        await websocket.accept()
        try:
            while True:
                raw = await websocket.receive_text()
                try:
                    message = json.loads(raw)
                except json.JSONDecodeError:
                    await websocket.send_text(json.dumps({
                        "type": "error",
                        "error": "invalid_json",
                        "message": "Expected JSON payload"
                    }))
                    continue

                result = await pipeline.process_message(message)
                await websocket.send_text(json.dumps(result, ensure_ascii=False))
        except WebSocketDisconnect:
            pass

    return app


app = create_app()


