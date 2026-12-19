import json
import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from fastapi.responses import FileResponse, StreamingResponse
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

load_dotenv()

API_KEY = os.getenv("GAPGPT_API_KEY", "").strip()
BASE_URL = os.getenv("GAPGPT_BASE_URL", "https://api.gapgpt.ir/v1").strip()
MODEL = os.getenv("GAPGPT_MODEL", "gpt-6-luna").strip()
APP_ENV = os.getenv("APP_ENV", "development").strip().lower()

# In production, set CORS_ORIGINS to the exact HTTPS origin(s) of the Ophis website.
_default_origins = "http://localhost:3000,http://127.0.0.1:3000,http://localhost:5173,http://127.0.0.1:5173"
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", _default_origins).split(",")
    if origin.strip()
]

app = FastAPI(title="Ophis Backend", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=30000)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=60)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=2048, ge=1, le=8192)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "ophis-backend"}


@app.post("/api/chat")
async def chat(request: ChatRequest):
    if not API_KEY:
        raise HTTPException(
            status_code=503,
            detail="Backend is not configured. Set GAPGPT_API_KEY in backend/.env.",
        )

    client = AsyncOpenAI(
        api_key=API_KEY,
        base_url=BASE_URL,
    )

    async def event_stream():
        try:
            stream = await client.chat.completions.create(
                model=MODEL,
                messages=[message.model_dump() for message in request.messages],
                temperature=request.temperature,
                max_tokens=request.max_tokens,
                stream=True,
            )

            async for chunk in stream:
                if not chunk.choices:
                    continue
                content = chunk.choices[0].delta.content
                if isinstance(content, str) and content:
                    payload = json.dumps(
                        {"type": "delta", "content": content},
                        ensure_ascii=False,
                    )
                    yield f"data: {payload}\n\n"

            yield 'data: {"type":"done"}\n\n'

        except Exception:
            # Do not expose upstream error details, credentials, or request headers.
            payload = json.dumps(
                {
                    "type": "error",
                    "message": "ارتباط با سرویس هوش مصنوعی ناموفق بود. تنظیمات API و دسترسی سرویس را بررسی کنید.",
                },
                ensure_ascii=False,
            )
            yield f"data: {payload}\n\n"
        finally:
            await client.close()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )


# Serve the Ophis web page from this same server (same address = no CORS problem).
# Only index.html is served, so main.py and other files stay private.
_SITE = Path(__file__).resolve().parent / "index.html"


@app.get("/", include_in_schema=False)
async def site():
    if not _SITE.is_file():
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(_SITE, media_type="text/html")
