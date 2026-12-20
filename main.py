import asyncio
import json
import os
import sys
import time
from contextlib import asynccontextmanager
from collections import defaultdict, deque
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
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

@asynccontextmanager
async def lifespan(_app):
    # Warm the engine in the background so the server itself starts immediately.
    task = asyncio.create_task(start_pool())
    yield
    task.cancel()
    await stop_pool()


app = FastAPI(title="Ophis Backend", version="0.1.0", lifespan=lifespan)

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


# ---------------------------------------------------------------------------
# Message limits (per visitor IP). Values can be changed with environment
# variables on the server; the defaults below are used when they are not set.
# ---------------------------------------------------------------------------
RATE_PER_MINUTE = int(os.getenv("RATE_PER_MINUTE", "20"))
RATE_PER_DAY = int(os.getenv("RATE_PER_DAY", "100"))
RATE_GLOBAL_PER_DAY = int(os.getenv("RATE_GLOBAL_PER_DAY", "3000"))

_hits = defaultdict(deque)  # ip -> times of accepted messages (last 24h)
_global_hits = deque()  # times of all accepted messages (last 24h)
_last_cleanup = 0.0


def peek_limits(ip, now):
    """Return None if this visitor may send an AI message now (nothing is counted),
    otherwise (scope, reset_at) where reset_at is a unix time."""
    global _last_cleanup
    day_ago = now - 86400
    if now - _last_cleanup > 600:
        _last_cleanup = now
        for k in [k for k, d in _hits.items() if not d or d[-1] <= day_ago]:
            del _hits[k]
    while _global_hits and _global_hits[0] <= day_ago:
        _global_hits.popleft()
    if len(_global_hits) >= RATE_GLOBAL_PER_DAY:
        return ("global", _global_hits[0] + 86400)
    q = _hits.get(ip)
    if q is None:
        return None
    while q and q[0] <= day_ago:
        q.popleft()
    if len(q) >= RATE_PER_DAY:
        return ("day", q[0] + 86400)
    recent = [t for t in q if t > now - 60]
    if len(recent) >= RATE_PER_MINUTE:
        return ("minute", recent[0] + 60)
    return None


def record_hit(ip, now):
    _hits[ip].append(now)
    _global_hits.append(now)


def check_limits(ip, now):
    """peek + count in one step (used by /api/chat)."""
    blocked = peek_limits(ip, now)
    if blocked:
        return blocked
    record_hit(ip, now)
    return None


# ---- Engine settings (/api/talk) ----
RATE_TALK_PER_MINUTE = int(os.getenv("RATE_TALK_PER_MINUTE", "60"))  # any message, per visitor
TALK_CONCURRENCY = int(os.getenv("TALK_CONCURRENCY", "1"))  # engine processes at once
TALK_TIMEOUT = int(os.getenv("TALK_TIMEOUT", "90"))  # seconds
RUNNER = Path(__file__).resolve().parent / "ophis_runner.py"
_talk_sem = asyncio.Semaphore(TALK_CONCURRENCY)
_talk_hits = defaultdict(deque)
_check_cache = {"t": 0.0, "v": None}


def limit_response(scope, reset_at, now):
    retry = max(1, int(reset_at - now) + 1)
    return JSONResponse(
        status_code=429,
        headers={"Retry-After": str(retry)},
        content={"error": "rate_limited", "scope": scope, "retry_after": retry, "reset_at": int(reset_at)},
    )


def talk_burst_blocked(ip, now):
    q = _talk_hits[ip]
    while q and q[0] <= now - 60:
        q.popleft()
    if len(q) >= RATE_TALK_PER_MINUTE:
        return q[0] + 60
    q.append(now)
    if len(_talk_hits) > 5000:
        for k in [k for k, d in _talk_hits.items() if not d or d[-1] <= now - 60]:
            del _talk_hits[k]
    return None


WARM_WORKERS = int(os.getenv("WARM_WORKERS", "1"))  # 0 = always use the slower one-process-per-message mode
_ENV = {**os.environ, "PYTHONPYCACHEPREFIX": os.getenv("PYTHONPYCACHEPREFIX", "/tmp/ophis_pycache")}
_pool = asyncio.Queue()
_workers = []


class WarmWorker:
    def __init__(self):
        self.proc = None

    async def start(self):
        self.proc = await asyncio.create_subprocess_exec(
            sys.executable, str(RUNNER), "--serve",
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.DEVNULL, env=_ENV, limit=16 * 1024 * 1024,
        )
        line = await asyncio.wait_for(self.proc.stdout.readline(), timeout=180)
        if b"ready" not in line:
            raise RuntimeError("worker did not start")

    async def ask(self, payload):
        self.proc.stdin.write(json.dumps(payload).encode("utf-8") + b"\n")
        await self.proc.stdin.drain()
        line = await asyncio.wait_for(self.proc.stdout.readline(), timeout=TALK_TIMEOUT)
        if not line:
            raise RuntimeError("worker died")
        return json.loads(line.decode("utf-8"))

    def kill(self):
        try:
            self.proc.kill()
        except Exception:
            pass


async def _add_worker():
    w = WarmWorker()
    try:
        await w.start()
    except Exception:
        w.kill()
        return False
    _workers.append(w)
    _pool.put_nowait(w)
    return True


async def start_pool():
    if WARM_WORKERS > 0 and RUNNER.is_file():
        await asyncio.gather(*[_add_worker() for _ in range(WARM_WORKERS)], return_exceptions=True)


async def stop_pool():
    for w in _workers:
        w.kill()


async def run_engine_cold(payload):
    """Slower fallback: a brand-new process for this one message."""
    async with _talk_sem:
        proc = await asyncio.create_subprocess_exec(
            sys.executable, str(RUNNER),
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE, env=_ENV, limit=16 * 1024 * 1024,
        )
        try:
            out, _err = await asyncio.wait_for(
                proc.communicate(json.dumps(payload).encode("utf-8")), timeout=TALK_TIMEOUT
            )
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
            raise HTTPException(status_code=504, detail="The engine took too long.")
    if proc.returncode != 0:
        raise HTTPException(status_code=500, detail="Engine error.")
    try:
        return json.loads(out.decode("utf-8"))
    except ValueError:
        raise HTTPException(status_code=500, detail="Engine returned an invalid answer.")


async def run_engine(payload):
    """Run one Ophis turn: on a warm worker if one is ready, otherwise cold."""
    if not _workers:
        return await run_engine_cold(payload)
    w = await _pool.get()
    try:
        result = await w.ask(payload)
    except Exception as exc:
        w.kill()
        if w in _workers:
            _workers.remove(w)
        asyncio.create_task(_add_worker())  # replace the broken worker
        if isinstance(exc, asyncio.TimeoutError):
            raise HTTPException(status_code=504, detail="The engine took too long.")
        return await run_engine_cold(payload)
    _pool.put_nowait(w)
    return result


class TalkRequest(BaseModel):
    text: str = Field(min_length=1, max_length=8000)
    state: str = Field(default="", max_length=3_000_000)
    extra: dict | None = None


@app.get("/health")
async def health():
    return {"status": "ok", "service": "ophis-backend"}


@app.post("/api/chat")
async def chat(request: ChatRequest, http_request: Request):
    if not API_KEY:
        raise HTTPException(
            status_code=503,
            detail="Backend is not configured. Set GAPGPT_API_KEY in backend/.env.",
        )

    ip = http_request.client.host if http_request.client else "unknown"
    now = time.time()
    blocked = check_limits(ip, now)
    if blocked:
        scope, reset_at = blocked
        retry = max(1, int(reset_at - now) + 1)
        return JSONResponse(
            status_code=429,
            headers={"Retry-After": str(retry)},
            content={
                "error": "rate_limited",
                "scope": scope,
                "retry_after": retry,
                "reset_at": int(reset_at),
            },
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


@app.post("/api/talk")
async def talk(req: TalkRequest, http_request: Request):
    """Run the Ophis engine on the server. The user's memory comes with the request
    and goes back with the answer; nothing is stored here."""
    ip = http_request.client.host if http_request.client else "unknown"
    now = time.time()
    burst = talk_burst_blocked(ip, now)
    if burst:
        return limit_response("minute", burst, now)
    if req.extra is not None and len(json.dumps(req.extra)) > 8_000_000:
        raise HTTPException(status_code=413, detail="Attachment is too large.")
    ai_ok = peek_limits(ip, now) is None
    result = await run_engine(
        {"text": req.text, "state": req.state, "extra": req.extra, "ai_allowed": ai_ok}
    )
    if result.get("ai_attempted"):
        t = time.time()
        if ai_ok:
            record_hit(ip, t)
        else:
            scope, reset_at = peek_limits(ip, t) or ("minute", t + 60)
            return limit_response(scope, reset_at, t)
    return {
        "reply": result.get("reply", ""),
        "state": result.get("state", ""),
        "used": bool(result.get("used")),
    }


@app.get("/api/engine-check")
async def engine_check():
    """Open this address in a browser to see that the engine works on the server."""
    now = time.time()
    if _check_cache["v"] is not None and now - _check_cache["t"] < 60:
        return _check_cache["v"]
    t0 = time.time()
    try:
        res = await run_engine({"text": "help", "state": "", "extra": None, "ai_allowed": False})
        v = {
            "ok": True,
            "total_seconds": round(time.time() - t0, 2),
            "engine_seconds": res.get("seconds"),
            "mode": "warm" if _workers else "cold",
            "workers": len(_workers),
            "reply_preview": str(res.get("reply", ""))[:80],
        }
    except HTTPException as e:
        v = {"ok": False, "error": e.detail}
    _check_cache["t"], _check_cache["v"] = now, v
    return v


# Serve the Ophis web page from this same server (same address = no CORS problem).
# Only index.html is served, so main.py and other files stay private.
_SITE = Path(__file__).resolve().parent / "index.html"


_LITE = Path(__file__).resolve().parent / "index_lite.html"


@app.get("/lite", include_in_schema=False)
async def lite():
    if not _LITE.is_file():
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(_LITE, media_type="text/html")


@app.get("/old", include_in_schema=False)
async def old_site():
    """The previous page (engine inside the browser), kept as a fallback."""
    if not _SITE.is_file():
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(_SITE, media_type="text/html")


@app.get("/", include_in_schema=False)
async def site():
    """Main page: the light version (engine on the server). Falls back to the old page."""
    page = _LITE if _LITE.is_file() else _SITE
    if not page.is_file():
        raise HTTPException(status_code=404, detail="Not found")
    return FileResponse(page, media_type="text/html")
