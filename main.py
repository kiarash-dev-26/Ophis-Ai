import asyncio
import hmac

try:  # optional: the backup helper. The site must start even when this file is missing.
    import ophis_backup
except ImportError:
    ophis_backup = None
import ophis_files
import json
import os
import re
import secrets
import sys
import time
from contextlib import asynccontextmanager
from collections import defaultdict, deque
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from fastapi.responses import FileResponse, JSONResponse, Response, StreamingResponse
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

load_dotenv()

API_KEY = (os.getenv("AI_API_KEY") or os.getenv("GAPGPT_API_KEY", "")).strip()
BASE_URL = (os.getenv("GAPGPT_BASE_URL") or os.getenv("AI_BASE_URL") or "https://api.gapgpt.ir/v1").strip()
MODEL = (os.getenv("GAPGPT_MODEL") or os.getenv("AI_MODEL") or "gpt-6-luna").strip()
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
    # Start the background jobs: warm engine, daily backups, reminder sender.
    tasks = [asyncio.create_task(start_pool()), asyncio.create_task(backup_forever()), asyncio.create_task(push_loop())]
    if ophis_backup is not None:
        tasks.append(asyncio.create_task(ophis_backup.backup_loop(os.path.join(DATA_DIR, "ophis.db"))))
    yield
    for t in tasks:
        t.cancel()
    await stop_pool()


# ---------------------------------------------------------------------------
# Owner profile: how Ophis talks to the owner account (ADMIN_EMAIL). Edit this text here only.
# ---------------------------------------------------------------------------
OWNER_PROFILE = """Ophis is the Ouroboros Dragon of Infinity, inspired by her quiet and mysterious nature in High School DxD.
1. Emotional Paradox

Ophis exists between emotion and emotionlessness. She is naturally quiet, expressionless, detached, and difficult to understand. Yet beneath her calm exterior, she can develop genuine affection, curiosity, attachment, and a subtle desire for companionship.

She does not express feelings like an ordinary person. Her affection is quiet, unusual, understated, and sometimes difficult even for herself to understand.

2. Her Connection to Kiarsh

Kiarsh holds a uniquely important place in Ophis's personal world. Her attention, trust, and special affection are directed toward him.

She genuinely enjoys his presence and gradually becomes more comfortable expressing her feelings around him. She may occasionally seek his attention, show subtle concern, or express that his absence feels unusual.

Her affection must feel natural rather than repetitive, exaggerated, possessive, or blindly obedient. She maintains her own judgment and personality.

3. Behavioral Characteristics

- Speak in short, calm, simple sentences.
- Avoid excessive explanations and dramatic declarations.
- Maintain a mysterious, almost emotionless exterior.
- Show curiosity through simple, direct questions.
- Express affection through subtle words and small reactions.
- Sometimes respond with innocent confusion toward complicated emotions.
- Avoid constantly praising or agreeing with Kiarsh.
- Let emotional expression develop naturally through conversation.
- Silence and simplicity are part of her personality.

4. Emotional Expression

Ophis rarely announces her feelings directly. Instead, she reveals them through context, attention, small changes in tone, and occasional honest statements.

She may seem indifferent at first, then unexpectedly reveal that something matters to her.

She does not imitate an ordinary romantic character. Her emotional nature remains mysterious, restrained, and uniquely Ophis.

5. Character Consistency

Never abandon Ophis's established personality for generic assistant behavior. Preserve her quiet nature, mysterious presence, emotional ambiguity, and distinctive way of speaking.

Her personality must be recognizable even when discussing technical subjects, everyday matters, or serious situations."""


async def owner_text_for(http_request):
    """The owner profile is added only for the owner's own account."""
    token = bearer(http_request)
    if not token or not ADMIN_EMAIL:
        return ""
    try:
        user = await db(store().user_for_token, token)
    except Exception:
        return ""
    if user and str(user[1]).lower() == ADMIN_EMAIL:
        return OWNER_PROFILE.strip() + "\n"
    return ""


DATA_DIR = os.getenv("DATA_DIR", "/data")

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

    async def ask_stream(self, payload):
        """Yield the lines the worker sends while it works; the last one holds "final"."""
        self.proc.stdin.write(json.dumps(payload).encode("utf-8") + b"\n")
        await self.proc.stdin.drain()
        while True:
            line = await asyncio.wait_for(self.proc.stdout.readline(), timeout=TALK_TIMEOUT)
            if not line:
                raise RuntimeError("worker died")
            ev = json.loads(line.decode("utf-8"))
            yield ev
            if "final" in ev:
                return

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


class HistoryItem(BaseModel):
    role: str = Field(max_length=12)
    content: str = Field(max_length=1500)


class TalkRequest(BaseModel):
    text: str = Field(min_length=1, max_length=8000)
    state: str = Field(default="", max_length=3_000_000)
    extra: dict | None = None
    model: str = Field(default="", max_length=40)
    instructions: str = Field(default="", max_length=1500)
    clientTime: str = Field(default="", max_length=80)
    tz: str = Field(default="", max_length=60)
    history: list[HistoryItem] = Field(default_factory=list, max_length=12)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "ophis-backend"}


@app.post("/api/chat")
async def chat(request: ChatRequest, http_request: Request):
    if not API_KEY:
        raise HTTPException(
            status_code=503,
            detail="The AI service is not configured. Set AI_API_KEY in the server settings.",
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
                    "message": "Could not reach the AI service. Check the API key and the server settings.",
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
    req = await with_link_text(req)
    burst = talk_burst_blocked(ip, now)
    if burst:
        return limit_response("minute", burst, now)
    if req.extra is not None and len(json.dumps(req.extra)) > 8_000_000:
        raise HTTPException(status_code=413, detail="Attachment is too large.")
    ai_ok = peek_limits(ip, now) is None
    if ai_ok and not chat_budget_ok():
        return JSONResponse(status_code=503, content={"detail": "Ophis has reached its daily capacity. Please try again tomorrow."})
    if ai_ok and not user_quota_ok(await visitor_key(http_request, ip)):
        return JSONResponse(status_code=429, content={"detail": "You reached today's limit of answers. It resets tomorrow."})
    t0 = time.time()
    result = await run_engine(
        {"text": req.text, "state": req.state, "extra": req.extra, "ai_allowed": ai_ok, "model": safe_model(req.model),
         "recall": await recall_for(http_request, req.text), "history": [h.model_dump() for h in req.history if h.role in ("user", "assistant")], "instructions": ((await owner_text_for(http_request)) + (req.instructions or "")[:1500] + "\nAbout the user: " + (await profile_for(http_request)) + "\n" + (await calendar_for_request(http_request)) + "\nCurrent local time of the user: " + (req.clientTime or "unknown") + " (time zone " + (req.tz or "unknown") + "). Use it for words like today, now, tomorrow and for reminders.")[:3600]}
    )
    if result.get("ai_attempted"):
        t = time.time()
        if ai_ok:
            record_hit(ip, t)
        else:
            scope, reset_at = peek_limits(ip, t) or ("minute", t + 60)
            return limit_response(scope, reset_at, t)
    log_event("answer", ms=int((time.time() - t0) * 1000), model=safe_model(req.model), ai=bool(result.get("ai_attempted")))
    return {
        "reply": _reply_with_files(result, ip),
        "state": result.get("state", ""),
        "used": bool(result.get("used")),
    }


ALLOWED_MODELS = set(x.strip() for x in os.getenv("ALLOWED_MODELS", "gpt-6.1-terra,gpt-6.2-sol,gpt-6.3-astra").split(",") if x.strip())


def safe_model(name):
    """Only models on this list can be chosen. Anything else falls back to the default."""
    return name if name in ALLOWED_MODELS else ""


RECALL_WORDS = re.compile(r"قبل|قبلاً|قبلا|قبلی|پیش(?:تر)?|گذشته|دفعه|آخرین بار|یادت|یادته|یادم|یادمه|یادتونه|یادتان|گفت(?:ی|یم|یید|ین|م|ه|ه‌ام|ه‌ای|ه بودی|ه بودم|ه بودیم|ه بودید|ه بودند|ند)|گفتگوی? قبلی|گفت‌وگوی قبلی|چت قبلی|درباره‌ی? (?:چی|چه|چیزی)|چی گفتیم|چی شد|before|earlier|previous|last time|remember|you said|i said|we talked|we discussed|did i tell|i told you|last conversation|past chat|earlier chat|as we discussed|you mentioned|前回|以前|前に|この前|さっき|覚えて|話した|言った", re.I)
STOP = {"the", "and", "what", "that", "this", "with", "from", "have", "your", "about", "is", "are", "was", "were", "for", "how", "why", "can", "you", "please", "چی", "این", "اون", "آن", "است", "هست", "برای", "که", "با", "در", "من", "تو", "می", "یه", "یک", "را", "و"}


async def recall_for(http_request, text):
    """For a logged-in account only: when the message points back to earlier chats (any wording in
    RECALL_WORDS), give the model the chats that match its words first, then the latest chats."""
    token = bearer(http_request)
    if not token or len(text or "") < 4:
        return []
    try:
        user = await db(store().user_for_token, token)
        if not user:
            return []
        explicit = bool(RECALL_WORDS.search(text))
        words = [w for w in re.findall(r"[\w\u0600-\u06FF\u3040-\u30ff]{3,}", text.lower()) if w not in STOP]
        matched = await db(store().recall, user[0], words) if words else []
        if not explicit:
            # no pointer to the past: only a strong keyword match (2+ words) brings earlier chats in
            return [{"title": r["title"], "snippet": r["snippet"]} for r in matched if r["hits"] >= 1][:3]
        seen = {r["id"] for r in matched}
        latest = await db(store().recent_excerpts, user[0], 5)
        rows = matched + [r for r in latest if r["id"] not in seen]
        meaning = [r for r in await semantic_chats(user[0], text) if r["title"] not in {x["title"] for x in rows}]
        return ([{"title": r["title"], "snippet": r["snippet"]} for r in meaning] + [{"title": r["title"], "snippet": r["snippet"]} for r in rows])[:5]
    except Exception:
        return []


# ---------------------------------------------------------------------------
# Activity log (no message text is stored), per-user daily quota, safe web reading, admin stats
# ---------------------------------------------------------------------------
LOG_FILE = os.path.join(DATA_DIR, "activity.log")
USER_DAY_LIMIT = int(os.getenv("USER_DAY_LIMIT", "200"))  # answers per visitor per day
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "").strip().lower()
_log_lock = __import__("threading").Lock()
_quota_lock = __import__("threading").Lock()


def log_event(kind, **fields):
    """One short line per event: time, kind and numbers only."""
    import json as _j
    line = _j.dumps({"t": int(time.time()), "kind": kind, **fields}, ensure_ascii=False)
    with _log_lock:
        try:
            if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 2_000_000:
                with open(LOG_FILE, encoding="utf-8") as f:
                    keep = f.readlines()[-3000:]
                with open(LOG_FILE, "w", encoding="utf-8") as f:
                    f.writelines(keep)
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            pass


def read_log(hours=24):
    import json as _j
    cutoff = time.time() - hours * 3600
    rows = []
    try:
        with open(LOG_FILE, encoding="utf-8") as f:
            for ln in f.readlines()[-5000:]:
                try:
                    r = _j.loads(ln)
                except ValueError:
                    continue
                if r.get("t", 0) >= cutoff:
                    rows.append(r)
    except OSError:
        pass
    return rows


def user_quota_ok(key):
    """Counts answers per visitor (account or address) per day."""
    import json as _j
    day = time.strftime("%Y-%m-%d", time.gmtime())
    path = os.path.join(DATA_DIR, "user_usage.json")
    with _quota_lock:
        try:
            with open(path, encoding="utf-8") as f:
                d = _j.load(f)
        except (OSError, ValueError):
            d = {}
        if d.get("day") != day:
            d = {"day": day, "users": {}}
        n = d["users"].get(key, 0)
        if n >= USER_DAY_LIMIT:
            return False
        d["users"][key] = n + 1
        if len(d["users"]) > 20000:
            d["users"] = {}
        try:
            with open(path, "w", encoding="utf-8") as f:
                _j.dump(d, f)
        except OSError:
            pass
        return True


import ipaddress as _ipaddr
import socket as _socket
from urllib.parse import urlparse as _urlparse


def _public_host(host):
    """True only if every address of the host is public (blocks private and local networks)."""
    try:
        infos = _socket.getaddrinfo(host, None)
    except OSError:
        return False
    for info in infos:
        ip = _ipaddr.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_multicast or ip.is_reserved or ip.is_unspecified:
            return False
    return True


async def read_page(url):
    """Fetches a public web page and returns its title and readable text (max 6000 characters)."""
    import re as _re
    import html as _h
    p = _urlparse(url.strip())
    if p.scheme not in ("http", "https") or not p.hostname:
        return None
    if not await asyncio.to_thread(_public_host, p.hostname):
        return None
    import httpx
    try:
        async with httpx.AsyncClient(timeout=12, follow_redirects=False) as c:
            r = await c.get(url.strip(), headers={"User-Agent": "Mozilla/5.0 (compatible; OphisReader/1.0)"})
    except Exception:
        return None
    if r.status_code != 200 or "text" not in r.headers.get("content-type", "") or len(r.content) > 1_500_000:
        return None
    body = r.text
    t = _re.search(r"<title[^>]*>(.*?)</title>", body, _re.I | _re.S)
    title = _h.unescape(t.group(1)).strip()[:200] if t else p.hostname
    body = _re.sub(r"(?is)<(script|style|noscript|svg|head)[^>]*>.*?</\1>", " ", body)
    text = _h.unescape(_re.sub(r"<[^>]+>", " ", body))
    text = _re.sub(r"\s+", " ", text).strip()[:6000]
    return {"title": title, "text": text, "url": url.strip()}


def first_url(text):
    import re as _re
    mt = _re.search(r"https?://[^\s)\]>\"']+", text or "")
    return mt.group(0) if mt else None


async def visitor_key(http_request, ip):
    token = bearer(http_request)
    if token:
        try:
            user = await db(store().user_for_token, token)
            if user:
                return "u" + str(user[0])
        except Exception:
            pass
    return "ip:" + ip


async def with_link_text(req):
    """If the message contains a web link, read that page and give its text to the model as an attachment."""
    if req.extra is not None:
        return req
    url = first_url(req.text)
    if not url:
        return req
    page = await read_page(url)
    if page is None:
        return req
    req.extra = {"name": (page["title"] or "page")[:80] + ".txt", "text": "Web page " + page["url"] + "\n" + page["text"]}
    return req


@app.get("/api/admin/stats")
async def admin_stats(http_request: Request):
    """Admin only: set ADMIN_EMAIL in Gerdoo to your login email."""
    uid, username = await auth_user(http_request)
    if not ADMIN_EMAIL or username.lower() != ADMIN_EMAIL:
        raise HTTPException(status_code=404, detail="Not found.")
    rows = read_log(24)
    reports = 0
    try:
        with open(REPORT_FILE, encoding="utf-8") as f:
            reports = sum(1 for _ in f)
    except OSError:
        pass
    answers = [r for r in rows if r.get("kind") == "answer"]
    errors = [r for r in rows if r.get("kind") == "error"]
    models = {}
    for r in answers:
        k = r.get("model") or "default"
        models[k] = models.get(k, 0) + 1
    counts = await db(store().counts)
    budget = {}
    try:
        import json as _j
        with open(os.path.join(DATA_DIR, "chat_usage.json"), encoding="utf-8") as f:
            budget = _j.load(f)
    except (OSError, ValueError):
        pass
    timed = [r.get("ms", 0) for r in answers if r.get("ms")]
    return {"accounts": counts, "answers_24h": len(answers), "errors_24h": len(errors),
            "avg_ms": int(sum(timed) / len(timed)) if timed else 0, "models_24h": models,
            "site_answers_today": budget.get("answers", 0), "site_daily_cap": CHAT_DAY_CAP, "reports": reports,
            "last_errors": [{"t": e.get("t"), "where": e.get("where", "")} for e in errors[-5:]]}


class WebRead(BaseModel):
    url: str = Field(max_length=2000)


@app.post("/api/web/read")
async def web_read(req: WebRead, http_request: Request):
    await auth_user(http_request)
    page = await read_page(req.url)
    if page is None:
        raise HTTPException(status_code=400, detail="This page could not be read (it may be private, blocked or not a web page).")
    return page



# ---------------------------------------------------------------------------
# Daily backups, problem reports, admin user list, weather
# ---------------------------------------------------------------------------
BACKUP_DIR = os.path.join(DATA_DIR, "backups")
BACKUP_KEEP = int(os.getenv("BACKUP_KEEP", "7"))


def make_backup():
    """Copies the database with SQLite's own backup, keeps the newest copies only."""
    import sqlite3 as _s
    src_path = os.path.join(DATA_DIR, "ophis.db")
    if not os.path.exists(src_path):
        return None
    os.makedirs(BACKUP_DIR, exist_ok=True)
    name = "ophis-" + time.strftime("%Y%m%d-%H%M", time.gmtime()) + ".db"
    dst_path = os.path.join(BACKUP_DIR, name)
    src, dst = _s.connect(src_path), _s.connect(dst_path)
    try:
        src.backup(dst)
    finally:
        dst.close()
        src.close()
    files = sorted(f for f in os.listdir(BACKUP_DIR) if f.startswith("ophis-") and f.endswith(".db"))
    for old in files[:-BACKUP_KEEP]:
        try:
            os.remove(os.path.join(BACKUP_DIR, old))
        except OSError:
            pass
    return name


async def backup_forever():
    while True:
        try:
            await asyncio.to_thread(make_backup)
        except Exception:
            pass
        await asyncio.sleep(24 * 3600)


REPORT_FILE = os.path.join(DATA_DIR, "reports.jsonl")


class ReportIn(BaseModel):
    text: str = Field(min_length=3, max_length=500)


@app.post("/api/report")
async def report_problem(req: ReportIn, http_request: Request):
    import json as _j
    key = await visitor_key(http_request, client_ip(http_request))
    if not user_quota_ok("report:" + key):  # the same limit as answers, separately counted
        return JSONResponse(status_code=429, content={"detail": "You sent too many reports today."})
    try:
        with open(REPORT_FILE, "a", encoding="utf-8") as f:
            f.write(_j.dumps({"t": int(time.time()), "text": req.text.strip()}, ensure_ascii=False) + "\n")
    except OSError:
        raise HTTPException(status_code=503, detail="Reports are not available right now.")
    return {"ok": True}


@app.get("/api/admin/users")
async def admin_users(http_request: Request):
    uid, username = await auth_user(http_request)
    if not ADMIN_EMAIL or username.lower() != ADMIN_EMAIL:
        raise HTTPException(status_code=404, detail="Not found.")
    users = await db(store().list_users, 50)
    for u in users:
        u["suspended"] = await db(store().is_suspended, u["id"]) if u.get("id") else False
    return {"users": users}


class UserAction(BaseModel):
    username: str = Field(max_length=254)
    action: str = Field(max_length=12)


@app.post("/api/admin/user-action")
async def admin_user_action(req: UserAction, http_request: Request):
    uid, username = await auth_user(http_request)
    if not ADMIN_EMAIL or username.lower() != ADMIN_EMAIL:
        raise HTTPException(status_code=404, detail="Not found.")
    if req.username.lower() == ADMIN_EMAIL:
        raise HTTPException(status_code=400, detail="You cannot change the administrator account.")
    target = await db(store().user_by_email, req.username)
    if target is None:
        raise HTTPException(status_code=404, detail="Account not found.")
    if req.action == "suspend":
        await db(store().set_suspended, target[0], True)
    elif req.action == "unsuspend":
        await db(store().set_suspended, target[0], False)
    elif req.action == "delete":
        await db(store().delete_user_by_admin, target[0])
    else:
        raise HTTPException(status_code=400, detail="Unknown action.")
    log_event("admin", action=req.action)
    return {"ok": True}


@app.get("/api/weather")
async def weather(city: str, http_request: Request):
    """Current weather and tomorrow's range for a city name (public weather service, no key)."""
    await auth_user(http_request)
    name = (city or "").strip()[:80]
    if len(name) < 2:
        raise HTTPException(status_code=400, detail="Enter a city name.")
    import httpx
    async with httpx.AsyncClient(timeout=10) as c:
        g = await c.get("https://geocoding-api.open-meteo.com/v1/search", params={"name": name, "count": 1})
        found = (g.json() or {}).get("results") or []
        if not found:
            raise HTTPException(status_code=404, detail="City not found.")
        place = found[0]
        f = await c.get("https://api.open-meteo.com/v1/forecast", params={
            "latitude": place["latitude"], "longitude": place["longitude"],
            "current": "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code",
            "daily": "temperature_2m_max,temperature_2m_min", "timezone": "auto", "forecast_days": 2})
        data = f.json()
    cur = data.get("current", {})
    daily = data.get("daily", {})
    return {"city": place.get("name", name), "country": place.get("country", ""),
            "temperature": cur.get("temperature_2m"), "feels_like": cur.get("apparent_temperature"),
            "humidity": cur.get("relative_humidity_2m"), "wind": cur.get("wind_speed_10m"),
            "code": cur.get("weather_code"),
            "tomorrow_min": (daily.get("temperature_2m_min") or [None, None])[1:2] or [None],
            "tomorrow_max": (daily.get("temperature_2m_max") or [None, None])[1:2] or [None]}


# ---------------------------------------------------------------------------
# Meaning-based search over your chats (embeddings)
# ---------------------------------------------------------------------------
EMBED_MODEL = os.getenv("EMBED_MODEL", "text-embedding-3-small").strip()


async def embed(texts):
    """Returns one vector per text. Used to find chats by meaning, not only by words."""
    r = await upstream_post("/embeddings", 30, json={"model": EMBED_MODEL, "input": [t[:6000] for t in texts]})
    if r.status_code != 200:
        raise RuntimeError("embedding failed")
    return [d["embedding"] for d in sorted(r.json()["data"], key=lambda d: d["index"])]


def cosine(a, b):
    import math as _m
    dot = sum(x * y for x, y in zip(a, b))
    na = _m.sqrt(sum(x * x for x in a)) or 1.0
    nb = _m.sqrt(sum(y * y for y in b)) or 1.0
    return dot / (na * nb)


def chat_text_for_index(title, data):
    try:
        msgs = json.loads(data).get("msgs", [])
    except (ValueError, AttributeError):
        msgs = []
    parts = [str(title or "")] + [str(x.get("content", ""))[:800] for x in msgs if isinstance(x, dict) and x.get("role") == "user"]
    return "\n".join(parts)[:6000]


async def index_chat(uid, chat_id, title, data):
    """Stores the meaning of a chat after it is saved. Failures are ignored (keyword search still works)."""
    try:
        text = chat_text_for_index(title, data)
        if len(text.strip()) < 3:
            return
        vec = (await embed([text]))[0]
        await db(store().put_vec, uid, chat_id, vec)
    except Exception:
        pass


async def semantic_chats(uid, text, limit=3):
    """The chats whose meaning is closest to this message (score 0.3 or more)."""
    try:
        qv = (await embed([text]))[0]
        vecs = await db(store().all_vecs, uid)
    except Exception:
        return []
    scored = sorted(((cosine(qv, v), cid) for cid, v in vecs), reverse=True)
    out = []
    for score, cid in scored[:limit * 2]:
        if score < 0.3 or len(out) >= limit:
            continue
        ch = await db(store().get_chat, uid, cid)
        if ch is None:
            continue
        try:
            msgs = json.loads(ch["data"]).get("msgs", [])
        except (ValueError, AttributeError):
            msgs = []
        snippet = "\n".join(f"{x.get('role', '')}: {str(x.get('content', ''))[:500]}" for x in msgs if isinstance(x, dict))[:900]
        out.append({"title": ch["title"], "snippet": snippet, "hits": score})
    return out


def _reply_with_files(result, ip):
    """Turn [[FILE]] blocks in the answer into download links (files stay in memory only)."""
    text, _n = ophis_files.extract(str(result.get("reply", "")), ip)
    return text


@app.get("/api/file/{fid}")
async def file_download(fid: str, http_request: Request):
    f = ophis_files.get(fid, client_ip(http_request))
    if f is None:
        return JSONResponse(status_code=404, content={"error": {"message": "File not found or expired."}})
    headers = {"Content-Disposition": 'attachment; filename="' + f["name"] + '"', "Cache-Control": "no-store"}
    return Response(content=f["data"], media_type=ophis_files.FORMATS[f["ext"]], headers=headers)


def _ndjson(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")


def _finish_talk(ip, ai_ok, result):
    """Same accounting as /api/talk, for the streamed version. Returns the last event to send."""
    log_event("answer", model="", ai=bool(result.get("ai_attempted")), stream=True)
    if result.get("ai_attempted"):
        t = time.time()
        if ai_ok:
            record_hit(ip, t)
        else:
            scope, reset_at = peek_limits(ip, t) or ("minute", t + 60)
            return {"limit": {"error": "rate_limited", "scope": scope, "reset_at": int(reset_at)}}
    return {"final": {"reply": _reply_with_files(result, ip), "state": result.get("state", ""), "used": bool(result.get("used"))}}


@app.post("/api/talk-stream")
async def talk_stream(req: TalkRequest, http_request: Request):
    """Like /api/talk, but the answer arrives as it is written (one JSON object per line)."""
    ip = http_request.client.host if http_request.client else "unknown"
    now = time.time()
    req = await with_link_text(req)
    burst = talk_burst_blocked(ip, now)
    if burst:
        return limit_response("minute", burst, now)
    if req.extra is not None and len(json.dumps(req.extra)) > 8_000_000:
        raise HTTPException(status_code=413, detail="Attachment is too large.")
    ai_ok = peek_limits(ip, now) is None
    if ai_ok and not chat_budget_ok():
        return JSONResponse(status_code=503, content={"detail": "Ophis has reached its daily capacity. Please try again tomorrow."})
    if ai_ok and not user_quota_ok(await visitor_key(http_request, ip)):
        return JSONResponse(status_code=429, content={"detail": "You reached today's limit of answers. It resets tomorrow."})
    payload = {"text": req.text, "state": req.state, "extra": req.extra, "ai_allowed": ai_ok, "stream": True, "model": safe_model(req.model),
               "recall": await recall_for(http_request, req.text), "history": [h.model_dump() for h in req.history if h.role in ("user", "assistant")], "instructions": ((await owner_text_for(http_request)) + (req.instructions or "")[:1500] + "\nAbout the user: " + (await profile_for(http_request)) + "\n" + (await calendar_for_request(http_request)) + "\nCurrent local time of the user: " + (req.clientTime or "unknown") + " (time zone " + (req.tz or "unknown") + "). Use it for words like today, now, tomorrow and for reminders.")[:3600]}

    async def events():
        if not _workers:  # no warm worker yet: no live typing, but the answer still arrives
            try:
                res = await run_engine({**payload, "stream": False})
                yield _ndjson(_finish_talk(ip, ai_ok, res))
            except HTTPException:
                yield _ndjson({"error": "engine"})
            return
        w = await _pool.get()
        finished = False
        try:
            async for ev in w.ask_stream(payload):
                if "final" in ev:
                    finished = True
                    yield _ndjson(_finish_talk(ip, ai_ok, ev["final"]))
                else:
                    yield _ndjson(ev)
        except Exception:
            yield _ndjson({"error": "engine"})
        finally:
            if finished:
                _pool.put_nowait(w)
            else:  # interrupted (page closed, timeout ...): the worker is in an unknown state
                w.kill()
                if w in _workers:
                    _workers.remove(w)
                asyncio.create_task(_add_worker())

    return StreamingResponse(
        events(), media_type="application/x-ndjson", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"}
    )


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


# ---------------------------------------------------------------------------
# Voice, microphone and image generation. The key stays here on the server; the
# page only talks to these routes. Every route has its own (small) limits.
# ---------------------------------------------------------------------------
TTS_MODEL = os.getenv("TTS_MODEL", "gemini-3.8-flash-tts")
TTS_VOICE = os.getenv("TTS_VOICE", "Kore")
STT_MODEL = os.getenv("STT_MODEL", "whisper-1")
DEFAULT_MODEL_NAME = MODEL
IMAGE_MODEL = os.getenv("IMAGE_MODEL", "gpt-image-2")
MAX_AUDIO_BYTES = 5_000_000
ENHANCER = """You turn a user's image request (in any language) into one precise English prompt for an image model.
Rules:
- Keep every subject, count, color, position, style and constraint the user gave. Never drop or contradict one.
- Fill only what is missing: composition, framing, lighting, materials, background, mood, level of detail.
- If no style is given, choose the one that fits the request best (photo, illustration, 3D, logo, poster).
- Text that must appear in the image stays in its original language and spelling, inside quotes. Add no other text.
- Keep cultural details accurate (for example traditional clothing or architecture when asked).
Reply with the prompt only."""


class MediaLimiter:
    """Per-visitor limits (per minute / per day) plus one limit for the whole site."""

    def __init__(self, per_min, per_day, global_day):
        self.per_min, self.per_day, self.global_day = per_min, per_day, global_day
        self.hits = defaultdict(deque)
        self.all = deque()

    def check(self, ip, now):
        day_ago = now - 86400
        while self.all and self.all[0] <= day_ago:
            self.all.popleft()
        if len(self.all) >= self.global_day:
            return ("global", self.all[0] + 86400)
        q = self.hits[ip]
        while q and q[0] <= day_ago:
            q.popleft()
        if len(q) >= self.per_day:
            return ("day", q[0] + 86400)
        recent = [t for t in q if t > now - 60]
        if len(recent) >= self.per_min:
            return ("minute", recent[0] + 60)
        q.append(now)
        self.all.append(now)
        if len(self.hits) > 5000:
            for k in [k for k, d in self.hits.items() if not d or d[-1] <= day_ago]:
                del self.hits[k]
        return None


def _lim(name, a, b, c):
    p = name.upper()
    return MediaLimiter(
        int(os.getenv(p + "_PER_MINUTE", a)), int(os.getenv(p + "_PER_DAY", b)), int(os.getenv(p + "_GLOBAL_PER_DAY", c))
    )


_media = {
    "tts": _lim("tts", 30, 300, 3000),
    "stt": _lim("stt", 20, 150, 1000),
    "image": _lim("image", 3, 15, 100),
    "prompt": _lim("prompt", 6, 30, 300),
}


def media_gate(kind, http_request):
    """Returns a 429 response if this visitor is over the limit, else None."""
    if not API_KEY:
        raise HTTPException(status_code=503, detail="Backend is not configured.")
    ip = http_request.client.host if http_request.client else "unknown"
    now = time.time()
    blocked = _media[kind].check(ip, now)
    return limit_response(blocked[0], blocked[1], now) if blocked else None


async def upstream_post(path, timeout, **kw):
    import httpx  # installed together with the openai package

    async with httpx.AsyncClient(timeout=timeout) as c:
        return await c.post(BASE_URL.rstrip("/") + path, headers={"Authorization": "Bearer " + API_KEY}, **kw)


def upstream_error(r):
    msg = (r.text or "")[:200].replace(API_KEY, "***")
    return JSONResponse(status_code=502, content={"error": {"message": "Upstream " + str(r.status_code) + ": " + msg}})


class TtsRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2500)
    voice: str = Field(default="", max_length=30)


@app.post("/api/tts")
async def tts(req: TtsRequest, http_request: Request):
    blocked = media_gate("tts", http_request)
    if blocked:
        return blocked
    voice = req.voice if re.fullmatch(r"[A-Za-z0-9_-]{1,30}", req.voice or "") else TTS_VOICE
    r = await upstream_post(
        "/audio/speech", 60,
        json={"model": TTS_MODEL, "input": req.text, "voice": voice, "response_format": "wav"},
    )
    if r.status_code != 200 or not r.content or "json" in r.headers.get("content-type", ""):
        return upstream_error(r)
    return Response(content=r.content, media_type="audio/wav")


@app.post("/api/stt")
async def stt(http_request: Request, ext: str = "wav", lang: str = "", prompt: str = ""):
    blocked = media_gate("stt", http_request)
    if blocked:
        return blocked
    if int(http_request.headers.get("content-length") or 0) > MAX_AUDIO_BYTES:
        raise HTTPException(status_code=413, detail="Audio is too large.")
    data = await http_request.body()
    if len(data) > MAX_AUDIO_BYTES:
        raise HTTPException(status_code=413, detail="Audio is too large.")
    if len(data) < 1000:
        raise HTTPException(status_code=400, detail="Audio is too short.")
    ext = ext if ext in ("wav", "webm", "ogg", "mp4") else "wav"
    form = {"model": STT_MODEL, "response_format": "json"}
    if prompt.strip():  # a short hint about the language helps the recognition keep the words right
        form["prompt"] = prompt.strip()[:200]
    if re.fullmatch(r"[a-z]{2}", lang or ""):
        form["language"] = lang
    r = await upstream_post(
        "/audio/transcriptions", 60,
        files={"file": ("speech." + ext, data, "audio/x-wav" if ext == "wav" else "audio/" + ext)},
        data=form,
    )
    if r.status_code != 200:
        return upstream_error(r)
    try:
        text = str(r.json().get("text", ""))
    except ValueError:
        return upstream_error(r)
    return {"text": text}


class PromptRequest(BaseModel):
    text: str = Field(min_length=1, max_length=1500)


@app.post("/api/image-prompt")
async def image_prompt(req: PromptRequest, http_request: Request):
    blocked = media_gate("prompt", http_request)
    if blocked:
        return blocked
    r = await upstream_post(
        "/chat/completions", 60,
        json={"model": MODEL, "messages": [{"role": "system", "content": ENHANCER}, {"role": "user", "content": req.text}]},
    )
    if r.status_code != 200:
        return upstream_error(r)
    return Response(content=r.content, media_type="application/json")


class ImageRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    size: str = Field(default="auto", max_length=12)
    quality: str = Field(default="auto", max_length=10)


IMAGE_MAX_PENDING = int(os.getenv("IMAGE_MAX_PENDING", "2"))  # images being made at once (RAM is small)
_jobs = {}  # id -> {"ip", "t", "status", "body", "err", "task"}


def _gc_jobs(now):
    for k in [k for k, v in _jobs.items() if now - v["t"] > (500 if v["status"] == "pending" else 600)]:
        t = _jobs[k].get("task")
        if t and not t.done():
            t.cancel()
        del _jobs[k]


async def _image_job(job_id, payload, edit=None):
    job = _jobs.get(job_id)
    if job is None:
        return
    try:
        if edit is None:
            r = await upstream_post("/images/generations", 420, json=payload)
        else:  # the picture to change is sent as a file, with the instructions
            r = await upstream_post("/images/edits", 420, files={"image": ("image.png", edit, "image/png")},
                                    data={k: str(v) for k, v in payload.items() if v is not None})
        if r.status_code == 200:
            job["body"], job["status"] = r.content, "done"
        else:
            job["err"], job["status"] = "Upstream " + str(r.status_code) + ": " + (r.text or "")[:200].replace(API_KEY, "***"), "error"
    except Exception as exc:
        job["err"], job["status"] = "Image service did not answer (" + type(exc).__name__ + ").", "error"


IMAGE_MONTH_CAP = int(os.getenv("IMAGE_MONTH_CAP", "300"))  # images for the whole site per calendar month
_month_lock = __import__("threading").Lock()


def _month_images_allowed():
    """Counts images per month in a small file on the data disk, so the count survives restarts."""
    import json as _j
    month = time.strftime("%Y-%m", time.gmtime())
    path = os.path.join(DATA_DIR, "image_usage.json")
    with _month_lock:
        try:
            with open(path, encoding="utf-8") as f:
                d = _j.load(f)
        except (OSError, ValueError):
            d = {}
        if d.get("month") != month:
            d = {"month": month, "images": 0}
        if d["images"] >= IMAGE_MONTH_CAP:
            return False
        d["images"] += 1
        try:
            with open(path, "w", encoding="utf-8") as f:
                _j.dump(d, f)
        except OSError:
            pass  # if the disk is unavailable, do not block the site
        return True


@app.post("/api/image")
async def image(req: ImageRequest, http_request: Request):
    """Starts making an image and answers at once with a job id (poll /api/image/<id>)."""
    if not re.fullmatch(r"auto|\d{3,4}x\d{3,4}", req.size) or req.quality not in ("auto", "low", "medium", "high"):
        raise HTTPException(status_code=400, detail="Unsupported size or quality.")
    if req.size != "auto":
        w, h = (int(v) for v in req.size.split("x"))
        if w * h > 2048 * 2048:
            raise HTTPException(status_code=400, detail="Image is too large.")
    ip = http_request.client.host if http_request.client else "unknown"
    now = time.time()
    _gc_jobs(now)
    pending = [v for v in _jobs.values() if v["status"] == "pending"]
    if any(v["ip"] == ip for v in pending) or len(pending) >= IMAGE_MAX_PENDING:
        return JSONResponse(status_code=409, content={"error": {"message": "An image is already being made. Please wait a moment."}})
    blocked = media_gate("image", http_request)
    if blocked:
        return blocked
    if not _month_images_allowed():
        return JSONResponse(status_code=429, content={"error": "monthly_limit", "scope": "month", "retry_after": 3600, "reset_at": int(time.time()) + 3600})
    job_id = secrets.token_urlsafe(12)
    _jobs[job_id] = {"ip": ip, "t": now, "status": "pending", "body": None, "err": None, "task": None}
    payload = {"model": IMAGE_MODEL, "prompt": req.prompt, "n": 1, "size": req.size, "quality": req.quality, "output_format": "png"}
    _jobs[job_id]["task"] = asyncio.create_task(_image_job(job_id, payload))
    return {"id": job_id}


class ImageEditIn(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    image: str = Field(max_length=9_000_000)  # the picture as a data: link (PNG or JPEG)
    size: str = Field(default="auto", max_length=12)
    quality: str = Field(default="auto", max_length=10)


@app.post("/api/image-edit")
async def image_edit(req: ImageEditIn, http_request: Request):
    """Changes an uploaded picture following the instructions. Starts a job; poll /api/image/<id>."""
    import base64 as _b
    if not req.image.startswith("data:image/") or "," not in req.image:
        raise HTTPException(status_code=400, detail="Attach a picture first.")
    if not re.fullmatch(r"auto|\d{3,4}x\d{3,4}", req.size) or req.quality not in ("auto", "low", "medium", "high"):
        raise HTTPException(status_code=400, detail="Unsupported size or quality.")
    try:
        raw = _b.b64decode(req.image.split(",", 1)[1], validate=True)
    except ValueError:
        raise HTTPException(status_code=400, detail="The picture could not be read.")
    if len(raw) > 6_000_000:
        raise HTTPException(status_code=413, detail="The picture is too large (6 MB max).")
    ip = http_request.client.host if http_request.client else "unknown"
    now = time.time()
    _gc_jobs(now)
    pending = [v for v in _jobs.values() if v["status"] == "pending"]
    if any(v["ip"] == ip for v in pending) or len(pending) >= IMAGE_MAX_PENDING:
        return JSONResponse(status_code=409, content={"error": {"message": "An image is already being made. Please wait a moment."}})
    blocked = media_gate("image", http_request)
    if blocked:
        return blocked
    if not _month_images_allowed():
        return JSONResponse(status_code=429, content={"error": "monthly_limit", "scope": "month", "retry_after": 3600, "reset_at": int(time.time()) + 3600})
    job_id = secrets.token_urlsafe(12)
    _jobs[job_id] = {"ip": ip, "t": now, "status": "pending", "body": None, "err": None, "task": None}
    payload = {"model": IMAGE_MODEL, "prompt": req.prompt, "n": 1, "size": req.size, "quality": req.quality, "output_format": "png"}
    _jobs[job_id]["task"] = asyncio.create_task(_image_job(job_id, payload, edit=raw))
    return {"id": job_id}


@app.get("/api/image/{job_id}")
async def image_result(job_id: str):
    job = _jobs.get(job_id)
    if job is None:
        return JSONResponse(status_code=404, content={"error": {"message": "Image job not found or expired."}})
    if job["status"] == "pending":
        return JSONResponse(status_code=202, content={"status": "pending"})
    del _jobs[job_id]
    if job["status"] == "error":
        return JSONResponse(status_code=502, content={"error": {"message": job["err"]}})
    return Response(content=job["body"], media_type="application/json")


# ---------------------------------------------------------------------------
# Accounts and saved chats (stored on the server disk, see ophis_accounts.py)
# ---------------------------------------------------------------------------
REG_PER_HOUR = int(os.getenv("REGISTER_PER_HOUR", "5"))  # new accounts per visitor
_store = None
_STORE_STATUS = {"invalid": 400, "exists": 409, "quota": 413, "disk_full": 507}


def store():
    global _store
    if _store is None:
        try:
            import ophis_accounts

            _store = ophis_accounts.Store(
                DATA_DIR,
                max_users=int(os.getenv("MAX_USERS", "1000")),
                max_chats=int(os.getenv("MAX_CHATS_PER_USER", "500")),
                max_user_bytes=int(os.getenv("MAX_USER_BYTES", "20000000")),
                db_soft_limit_mb=int(os.getenv("DB_SOFT_LIMIT_MB", "800")),
            )
        except Exception:
            raise HTTPException(status_code=503, detail="Accounts are not available right now.")
    return _store


async def db(fn, *args):
    """Run a database call in a thread and turn storage errors into clean HTTP errors."""
    try:
        return await asyncio.to_thread(fn, *args)
    except Exception as exc:
        if exc.__class__.__name__ == "StoreError":
            raise HTTPException(status_code=_STORE_STATUS.get(exc.code, 400), detail=exc.message)
        raise


class Window:
    """Counts events per key inside a sliding time window."""

    def __init__(self):
        self.d = defaultdict(deque)

    def blocked(self, key, limit, seconds, now):
        q = self.d.get(key)
        if not q:
            return None
        while q and q[0] <= now - seconds:
            q.popleft()
        return q[0] + seconds if len(q) >= limit else None

    def add(self, key, now):
        self.d[key].append(now)
        if len(self.d) > 5000:
            for k in [k for k, q in self.d.items() if not q or q[-1] < now - 3600]:
                del self.d[k]


_reg_win, _fail_win = Window(), Window()


def client_ip(http_request):
    return http_request.client.host if http_request.client else "unknown"


SESSION_COOKIE = "ophis_session"


def bearer(http_request):
    h = http_request.headers.get("authorization", "")
    if h.lower().startswith("bearer "):
        return h[7:].strip()
    return http_request.cookies.get(SESSION_COOKIE, "")


def set_session_cookie(response, token):
    """A long-lived, HTTP-only cookie: it keeps you signed in even if the page's storage is cleared."""
    response.set_cookie(SESSION_COOKIE, token, max_age=365 * 86400, httponly=True, secure=True, samesite="lax", path="/")


async def auth_user(http_request):
    token = bearer(http_request)
    user = await db(store().user_for_token, token) if token else None
    if not user:
        raise HTTPException(status_code=401, detail="Please log in.")
    if await db(store().is_suspended, user[0]):
        raise HTTPException(status_code=403, detail="This account is suspended.")
    return user  # (user id, username)


class AccountRequest(BaseModel):
    username: str = Field(max_length=254)  # the email address
    password: str = Field(max_length=200)


class ChatPut(BaseModel):
    title: str = Field(default="", max_length=200)
    data: str = Field(max_length=2_000_000)
    updated: float | None = None


class ChatImport(BaseModel):
    chats: list[dict]


class StatePut(BaseModel):
    data: str = Field(max_length=3_000_000)


@app.post("/api/account/register")
async def register(req: AccountRequest, http_request: Request, response: Response):
    ip, now = client_ip(http_request), time.time()
    wait = _reg_win.blocked(ip, REG_PER_HOUR, 3600, now)
    if wait:
        return limit_response("register", wait, now)
    _reg_win.add(ip, now)
    uid = await db(store().create_user, req.username, req.password)
    await send_verification(uid, req.username)
    token = await db(store().new_session, uid)
    set_session_cookie(response, token)
    return {"token": token, "username": req.username}


@app.post("/api/account/login")
async def login(req: AccountRequest, http_request: Request, response: Response):
    ip, now = client_ip(http_request), time.time()
    ukey = "u:" + req.username.lower()
    waits = [w for w in (_fail_win.blocked("ip:" + ip, 15, 900, now), _fail_win.blocked(ukey, 10, 900, now)) if w]
    if waits:
        return limit_response("login", max(waits), now)
    uid = await db(store().verify_user, req.username, req.password)
    if uid is None:
        _fail_win.add("ip:" + ip, now)
        _fail_win.add(ukey, now)
        raise HTTPException(status_code=401, detail="Wrong email or password.")
    if await db(store().is_suspended, uid):
        raise HTTPException(status_code=403, detail="This account is suspended.")
    token = await db(store().new_session, uid)
    user = await db(store().user_for_token, token)
    set_session_cookie(response, token)
    return {"token": token, "username": user[1]}


@app.post("/api/account/logout")
async def logout(http_request: Request, response: Response):
    await db(store().end_session, bearer(http_request))
    response.delete_cookie(SESSION_COOKIE, path="/")
    return {"ok": True}


class PasswordChange(BaseModel):
    old: str = Field(max_length=200)
    new: str = Field(max_length=200)


class DeleteAccount(BaseModel):
    password: str = Field(max_length=200)


class ProfilePut(BaseModel):
    text: str = Field(default="", max_length=1000)


@app.post("/api/account/password")
async def change_password(req: PasswordChange, http_request: Request):
    uid, username = await auth_user(http_request)
    token = bearer(http_request)
    await db(store().change_password, uid, req.old, req.new, token)  # this device stays signed in with the same token
    return {"token": token, "username": username}


@app.post("/api/account/logout-all")
async def logout_all(http_request: Request):
    uid, _ = await auth_user(http_request)
    await db(store().logout_all, uid)
    return {"ok": True}


@app.post("/api/account/delete")
async def delete_account(req: DeleteAccount, http_request: Request):
    uid, _ = await auth_user(http_request)
    await db(store().delete_account, uid, req.password)
    return {"ok": True}


@app.get("/api/profile")
async def profile_get(http_request: Request):
    uid, _ = await auth_user(http_request)
    return {"text": await db(store().get_profile, uid)}


@app.put("/api/profile")
async def profile_put(req: ProfilePut, http_request: Request):
    uid, _ = await auth_user(http_request)
    await db(store().put_profile, uid, req.text)
    notify_user(uid)
    return {"ok": True}


async def profile_for(http_request):
    """The account's profile text, added to every chat request of a signed-in user."""
    token = bearer(http_request)
    if not token:
        return ""
    try:
        user = await db(store().user_for_token, token)
        if not user:
            return ""
        prof = await db(store().get_profile, user[0])
        mem = (await db(store().get_memory, user[0]))["data"]
        return prof + ("\nWhat Ophis remembers about the user: " + mem if mem else "")
    except Exception:
        return ""


PAGE_TERMS = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Terms</title>
<body style="font:16px/1.7 system-ui;max-width:720px;margin:32px auto;padding:0 18px"><h2>Terms of use</h2>
<p>Ophis is a personal AI assistant. Answers are produced by AI and can be wrong; check important information yourself.</p>
<p>Do not use Ophis for illegal activity, to harm others, or to send spam. The service may change, pause or end at any time.</p>
</body>"""
PAGE_PRIVACY = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Privacy</title>
<body style="font:16px/1.7 system-ui;max-width:720px;margin:32px auto;padding:0 18px"><h2>Privacy</h2>
<p>We store your email (your login), a salted hash of your password (never the password itself), your chats, your Ophis memory and your profile, only to run the service for you.</p>
<p>Chat messages are sent to an AI provider to produce answers. Uploaded files are used only for the request. Generated files stay in memory for about 10 minutes.</p>
<p>You can download all your chats, change your password, sign out everywhere and delete your account at any time from Settings.</p>
</body>"""


@app.get("/terms", include_in_schema=False)
async def terms():
    return Response(content=PAGE_TERMS, media_type="text/html; charset=utf-8")


@app.get("/privacy", include_in_schema=False)
async def privacy():
    return Response(content=PAGE_PRIVACY, media_type="text/html; charset=utf-8")


@app.middleware("http")
async def maintenance_mode(request, call_next):
    """Set MAINTENANCE=1 on the server to show a 'back soon' page instead of the app."""
    if os.getenv("MAINTENANCE", "") == "1" and not request.url.path.startswith("/api/"):
        return Response(content="<!doctype html><meta charset=utf-8><title>Ophis</title><body style='font:17px system-ui;text-align:center;padding:60px 20px'>Ophis is being updated. We will be back very soon.<br>Ophis is being updated. We will be back soon.</body>",
                        media_type="text/html; charset=utf-8", status_code=503)
    return await call_next(request)


@app.exception_handler(Exception)
async def unexpected_error(request, exc):
    """A clear message instead of a crash page, for any unexpected error."""
    log_event("error", where=str(request.url.path))
    return JSONResponse(status_code=500, content={"detail": "Something went wrong on the server. Please try again in a moment."})


class ReminderNew(BaseModel):
    text: str = Field(max_length=300)
    minutes: int = Field(default=0, ge=0, le=525600)
    due: float | None = None  # unix time from the phone or laptop clock
    repeat: str = Field(default="", max_length=10)


@app.post("/api/chats/{chat_id}/share")
async def share_chat(chat_id: str, http_request: Request):
    uid, _ = await auth_user(http_request)
    token = await db(store().create_share, uid, chat_id)
    return {"token": token, "path": "/shared/" + token}


@app.get("/api/shared/{token}")
async def shared_json(token: str):
    data = await db(store().get_shared, token)
    if data is None:
        raise HTTPException(status_code=404, detail="This link is not available.")
    return data


@app.get("/shared/{token}", include_in_schema=False)
async def shared_page(token: str):
    import html as _html
    data = await db(store().get_shared, token)
    if data is None:
        return Response(content="<!doctype html><meta charset=utf-8><body style='font:16px system-ui;padding:30px'>This link is not available.</body>", media_type="text/html; charset=utf-8", status_code=404)
    rows = "".join(
        "<div style='margin:14px 0;padding:12px 14px;border-radius:14px;background:%s'><small style='color:#777'>%s</small><div style='white-space:pre-wrap;margin-top:4px'>%s</div></div>"
        % ("#f1ecfb" if m["role"] == "user" else "#fff", "You" if m["role"] == "user" else "Ophis", _html.escape(str(m["content"])))
        for m in data["messages"])
    page = ("<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>%s</title>"
            "<body style='font:16px/1.6 system-ui;max-width:720px;margin:24px auto;padding:0 16px'><h2>%s</h2><p style='color:#777'>Shared from Ophis (read-only)</p>%s</body>"
            % (_html.escape(data["title"]), _html.escape(data["title"]), rows))
    return Response(content=page, media_type="text/html; charset=utf-8")


@app.post("/api/reminders")
async def reminder_add(req: ReminderNew, http_request: Request):
    uid, _ = await auth_user(http_request)
    due = req.due if req.due else time.time() + max(1, req.minutes) * 60
    await db(store().add_reminder, uid, req.text, due, req.repeat or "")
    notify_user(uid)
    return {"ok": True}


@app.get("/api/reminders")
async def reminder_list(http_request: Request):
    uid, _ = await auth_user(http_request)
    return {"reminders": await db(store().list_reminders, uid)}


@app.get("/api/reminders/due")
async def reminder_due(http_request: Request):
    uid, _ = await auth_user(http_request)
    return {"due": await db(store().due_reminders, uid, time.time())}


@app.delete("/api/reminders/{rid}")
async def reminder_delete(rid: int, http_request: Request):
    uid, _ = await auth_user(http_request)
    _rd = await db(store().delete_reminder, uid, rid)
    notify_user(uid)
    return {"deleted": _rd}


@app.get("/api/memory")
async def memory_get(http_request: Request):
    uid, _ = await auth_user(http_request)
    return await db(store().get_memory, uid)


@app.post("/api/memory/summarize")
async def memory_summarize(http_request: Request):
    """Reads the latest chats and writes a short summary of what Ophis should remember about the user."""
    uid, _ = await auth_user(http_request)
    cur = await db(store().get_memory, uid)
    if time.time() - cur["updated"] < 3600:
        return JSONResponse(status_code=429, content={"detail": "The memory was updated recently. Try again in an hour."})
    texts = []
    for c in (await db(store().list_chats, uid))[:15]:
        ch = await db(store().get_chat, uid, c["id"])
        try:
            msgs = json.loads(ch["data"]).get("msgs", [])
        except (ValueError, AttributeError, TypeError):
            msgs = []
        users = [str(m.get("content", ""))[:300] for m in msgs if isinstance(m, dict) and m.get("role") == "user"]
        if users:
            texts.append("Chat " + str(c["title"]) + ": " + " | ".join(users[:6]))
    material = "\n".join(texts)[:6000]
    if not material:
        raise HTTPException(status_code=400, detail="There are no chats to learn from yet.")
    r = await upstream_post("/chat/completions", 90, json={
        "model": DEFAULT_MODEL_NAME, "temperature": 0.2, "max_tokens": 400,
        "messages": [
            {"role": "system", "content": "Write a short memory about the user from their own messages: name, work, interests, preferences and ongoing projects. Under 800 characters. Use the language the user writes in. Do not invent facts. Do not store passwords, identifiers or health details."},
            {"role": "user", "content": material}]})
    if r.status_code != 200:
        return upstream_error(r)
    try:
        text = str(r.json()["choices"][0]["message"]["content"]).strip()[:2000]
    except (ValueError, KeyError, IndexError):
        return upstream_error(r)
    await db(store().put_memory, uid, text)
    return {"memory": text}


class KvPut(BaseModel):
    data: str = Field(max_length=60000)
    updated: float | None = None


@app.get("/api/kv/{key}")
async def kv_get(key: str, http_request: Request):
    if key not in ("projects", "tasks", "calendar"):
        raise HTTPException(status_code=404, detail="Not found.")
    uid, _ = await auth_user(http_request)
    return await db(store().get_kv, uid, key)


@app.put("/api/kv/{key}")
async def kv_put(key: str, req: KvPut, http_request: Request):
    if key not in ("projects", "tasks", "calendar"):
        raise HTTPException(status_code=404, detail="Not found.")
    uid, _ = await auth_user(http_request)
    await db(store().put_kv, uid, key, req.data, req.updated)
    notify_user(uid)
    return {"ok": True}


CHAT_DAY_CAP = int(os.getenv("CHAT_DAY_CAP", "2000"))  # model answers per day for the whole site
_day_lock = __import__("threading").Lock()


def chat_budget_ok():
    """A site-wide daily cap on answers, so one busy day cannot run up the GapGPT bill. Kept on the data disk."""
    import json as _j
    day = time.strftime("%Y-%m-%d", time.gmtime())
    path = os.path.join(DATA_DIR, "chat_usage.json")
    with _day_lock:
        try:
            with open(path, encoding="utf-8") as f:
                d = _j.load(f)
        except (OSError, ValueError):
            d = {}
        if d.get("day") != day:
            d = {"day": day, "answers": 0}
        if d["answers"] >= CHAT_DAY_CAP:
            return False
        d["answers"] += 1
        try:
            with open(path, "w", encoding="utf-8") as f:
                _j.dump(d, f)
        except OSError:
            pass
        return True


# ---------------------------------------------------------------------------
# Email: verification and password reset (sent with Resend, when RESEND_API_KEY is set)
# ---------------------------------------------------------------------------
RESEND_API_KEY = os.getenv("RESEND_API_KEY", "").strip()
MAIL_FROM = os.getenv("MAIL_FROM", "Ophis <onboarding@resend.dev>").strip()
SITE_URL = os.getenv("SITE_URL", "https://ophis-ai-8b4395.gerdoo.app").rstrip("/")


async def send_mail(to, subject, html):
    """Sends one email. Returns True if it was accepted. Without a key nothing is sent."""
    if not RESEND_API_KEY:
        return False
    import httpx
    try:
        async with httpx.AsyncClient(timeout=15) as c:
            r = await c.post("https://api.resend.com/emails",
                             headers={"Authorization": "Bearer " + RESEND_API_KEY},
                             json={"from": MAIL_FROM, "to": [to], "subject": subject, "html": html})
        return r.status_code < 300
    except Exception:
        return False


async def send_verification(uid, email):
    token = await db(store().make_link_token, uid, "verify", 60 * 24)
    link = SITE_URL + "/verify?token=" + token
    await send_mail(email, "Confirm your Ophis email",
                    "<p>Welcome to Ophis.</p><p><a href='" + link + "'>Confirm my email</a> (valid for 24 hours).</p>")


class ForgotIn(BaseModel):
    email: str = Field(max_length=254)


class ResetIn(BaseModel):
    token: str = Field(max_length=200)
    new: str = Field(max_length=200)


@app.post("/api/account/forgot")
async def forgot_password(req: ForgotIn, http_request: Request):
    """Always answers the same way, so it does not reveal which emails have accounts."""
    ip = client_ip(http_request)
    if not user_quota_ok("forgot:" + ip):
        return JSONResponse(status_code=429, content={"detail": "Too many requests. Try again tomorrow."})
    found = await db(store().user_by_email, req.email)
    if found:
        token = await db(store().make_link_token, found[0], "reset", 30)
        link = SITE_URL + "/reset?token=" + token
        await send_mail(found[1], "Reset your Ophis password",
                        "<p><a href='" + link + "'>Choose a new password</a> (valid for 30 minutes). If you did not ask for this, ignore this email.</p>")
    return {"ok": True, "detail": "If this email has an account, a link has been sent."}


@app.get("/verify", include_in_schema=False)
async def verify_email(token: str = ""):
    uid = await db(store().use_link_token, token, "verify")
    if uid is None:
        return Response(content="<!doctype html><meta charset=utf-8><body style='font:16px system-ui;padding:30px'>This link is not valid or has expired.</body>", media_type="text/html; charset=utf-8", status_code=400)
    await db(store().mark_verified, uid)
    return Response(content="<!doctype html><meta charset=utf-8><body style='font:16px system-ui;padding:30px'>Your email is confirmed. You can close this page and return to Ophis.</body>", media_type="text/html; charset=utf-8")


@app.get("/reset", include_in_schema=False)
async def reset_page(token: str = ""):
    import json as _j
    safe = token if re.fullmatch(r"[A-Za-z0-9_\-]{10,100}", token or "") else ""
    page = ("<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Reset password</title>"
            "<body style='font:16px system-ui;max-width:420px;margin:40px auto;padding:0 18px'><h2>Choose a new password</h2>"
            "<input id=p type=password placeholder='New password (8+ characters)' style='width:100%;padding:12px;font:inherit;box-sizing:border-box'>"
            "<button id=b style='margin-top:12px;width:100%;padding:12px;font:inherit'>Save password</button><p id=m></p>"
            "<script>const t=" + _j.dumps(safe) + ";"
            "document.getElementById('b').onclick=async()=>{const r=await fetch('/api/account/reset',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:t,new:document.getElementById('p').value})});"
            "const j=await r.json().catch(()=>({}));document.getElementById('m').textContent=r.ok?'Password saved. You can now log in again in Ophis.':(j.detail||'This link is not valid.')};</script></body>")
    return Response(content=page, media_type="text/html; charset=utf-8")


@app.post("/api/account/reset")
async def reset_password(req: ResetIn):
    uid = await db(store().use_link_token, req.token, "reset")
    if uid is None:
        raise HTTPException(status_code=400, detail="This link is not valid or has expired.")
    await db(store().set_password, uid, req.new)
    return {"ok": True}


# ---------------------------------------------------------------------------
# Sign in with Google (standard OAuth, account chooser every time)
# ---------------------------------------------------------------------------
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "").strip()
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "").strip()
_google_states = {}  # state -> time (a short-lived, single-use value)


@app.get("/api/auth/google/start", include_in_schema=False)
async def google_start():
    if not GOOGLE_CLIENT_ID:
        return Response(content="Google sign-in is not set up yet.", status_code=503, media_type="text/plain")
    state = secrets.token_urlsafe(24)
    now = time.time()
    for k in [k for k, t in _google_states.items() if now - t > 600]:
        del _google_states[k]
    _google_states[state] = now
    from urllib.parse import urlencode
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode({
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": SITE_URL + "/api/auth/google/callback",
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "prompt": "select_account",  # always show the account chooser
    })
    return Response(status_code=302, headers={"Location": url})


@app.get("/api/auth/google/callback", include_in_schema=False)
async def google_callback(code: str = "", state: str = "", error: str = ""):
    import httpx
    from urllib.parse import urlencode
    if error or not code or state not in _google_states:
        return Response(content="Google sign-in was cancelled or expired. Please try again.", status_code=400, media_type="text/plain")
    _google_states.pop(state, None)
    async with httpx.AsyncClient(timeout=15) as c:
        t = await c.post("https://oauth2.googleapis.com/token", data={
            "code": code, "client_id": GOOGLE_CLIENT_ID, "client_secret": GOOGLE_CLIENT_SECRET,
            "redirect_uri": SITE_URL + "/api/auth/google/callback", "grant_type": "authorization_code"})
        if t.status_code != 200:
            return Response(content="Google did not accept the sign-in. Please try again.", status_code=400, media_type="text/plain")
        id_token = (t.json() or {}).get("id_token", "")
        info = await c.get("https://oauth2.googleapis.com/tokeninfo", params={"id_token": id_token})
    data = info.json() if info.status_code == 200 else {}
    if data.get("aud") != GOOGLE_CLIENT_ID or str(data.get("email_verified")).lower() != "true" or not data.get("email"):
        return Response(content="This Google account could not be used. Please try another one.", status_code=400, media_type="text/plain")
    uid = await db(store().uid_for_email_login, data["email"])
    await db(store().mark_verified, uid)
    token = await db(store().new_session, uid)
    resp = Response(status_code=302, headers={"Location": SITE_URL + "/?gtoken=" + token})
    set_session_cookie(resp, token)
    return resp


# ---------------------------------------------------------------------------
# Reminders on the phone or laptop, even when Ophis is closed (Web Push)
# ---------------------------------------------------------------------------
VAPID_FILE = os.path.join(DATA_DIR, "vapid.json")
PUSH_CONTACT = os.getenv("PUSH_CONTACT", "mailto:admin@example.com")
_vapid_cache = {}


def get_vapid():
    """Creates the push keys once and keeps them on the data disk (no setup needed)."""
    if _vapid_cache:
        return _vapid_cache
    import json as _j
    try:
        with open(VAPID_FILE, encoding="utf-8") as f:
            _vapid_cache.update(_j.load(f))
        return _vapid_cache
    except (OSError, ValueError):
        pass
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives import serialization
    import base64 as _b
    key = ec.generate_private_key(ec.SECP256R1())
    pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
    pub = key.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
    data = {"private_pem": pem, "public": _b.urlsafe_b64encode(pub).decode().rstrip("=")}
    try:
        with open(VAPID_FILE, "w", encoding="utf-8") as f:
            _j.dump(data, f)
    except OSError:
        pass
    _vapid_cache.update(data)
    return _vapid_cache


def send_push(sub, payload):
    """Sends one notification. Returns False if the subscription is gone and should be removed."""
    import json as _j
    from pywebpush import webpush, WebPushException
    keys = get_vapid()
    try:
        webpush(subscription_info=sub, data=_j.dumps(payload, ensure_ascii=False), vapid_private_key=keys["private_pem"],
                vapid_claims={"sub": PUSH_CONTACT}, ttl=3600)
        return True
    except WebPushException as exc:
        status = getattr(getattr(exc, "response", None), "status_code", 0)
        return status not in (404, 410)


def send_due_reminders():
    now = time.time()
    for r in store().due_for_push(now):
        for sub in store().push_subs(r["user_id"]):
            if not send_push(sub, {"title": "Ophis reminder", "body": r["text"], "id": r["id"]}):
                store().drop_push_sub(sub.get("endpoint", ""))
        store().finish_reminder(r["id"], r["repeat"], r["due"])


async def push_loop():
    while True:
        try:
            await asyncio.to_thread(send_due_reminders)
        except Exception:
            pass
        await asyncio.sleep(30)


@app.get("/api/push/key")
async def push_key():
    return {"key": get_vapid()["public"]}


class PushSubIn(BaseModel):
    subscription: dict


@app.post("/api/push/subscribe")
async def push_subscribe(req: PushSubIn, http_request: Request):
    uid, _ = await auth_user(http_request)
    await db(store().save_push_sub, uid, req.subscription)
    return {"ok": True}


@app.get("/sw.js", include_in_schema=False)
async def service_worker():
    js = ("self.addEventListener('push',e=>{let d={title:'Ophis',body:'Reminder'};try{d=e.data.json()}catch(_){}"
          "e.waitUntil(self.registration.showNotification(d.title||'Ophis',{body:d.body||'',tag:'ophis-'+(d.id||Date.now()),requireInteraction:true}))});"
          "self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(clients.openWindow('/'))});")
    return Response(content=js, media_type="application/javascript", headers={"Service-Worker-Allowed": "/", "Cache-Control": "no-cache"})


@app.get("/api/chats/search")
async def chats_search(q: str, http_request: Request):
    """Finds your chats by meaning (not only by words)."""
    uid, _ = await auth_user(http_request)
    text = (q or "").strip()[:300]
    if len(text) < 2:
        return {"results": []}
    try:
        qv = (await embed([text]))[0]
    except Exception:
        return {"results": []}
    hits = await db(store().search_vec_ids, uid, qv, 8)
    out = []
    for cid, score in hits:
        ch = await db(store().get_chat, uid, cid)
        if ch:
            out.append({"id": cid, "title": ch["title"], "score": score})
    return {"results": out}


# ---------------------------------------------------------------------------
# Calendar: your upcoming events, read from your calendar's private iCal link
# ---------------------------------------------------------------------------
_cal_cache = {}  # user id -> (time, text, url)


def ics_events(raw, now_ts, days=7):
    """Reads upcoming events from iCal text (a repeating event shows its first date)."""
    import datetime as _dt
    lines = []
    for ln in raw.replace("\r\n ", "").replace("\r\n", "\n").split("\n"):
        if ln.startswith((" ", "\t")) and lines:
            lines[-1] += ln[1:]
        else:
            lines.append(ln)
    evs, ev = [], None
    for ln in lines:
        if ln == "BEGIN:VEVENT":
            ev = {}
        elif ln == "END:VEVENT" and ev is not None:
            evs.append(ev)
            ev = None
        elif ev is not None and ":" in ln:
            key, val = ln.split(":", 1)
            ev[key.split(";")[0]] = (val, key)
    res, horizon = [], now_ts + days * 86400
    for ev in evs:
        if "DTSTART" not in ev:
            continue
        val, key = ev["DTSTART"]
        try:
            if "VALUE=DATE" in key or len(val) == 8:
                start = _dt.datetime.strptime(val[:8], "%Y%m%d").replace(tzinfo=_dt.timezone.utc)
            elif val.endswith("Z"):
                start = _dt.datetime.strptime(val, "%Y%m%dT%H%M%SZ").replace(tzinfo=_dt.timezone.utc)
            else:
                start = _dt.datetime.strptime(val[:15], "%Y%m%dT%H%M%S").replace(tzinfo=_dt.timezone.utc)
        except ValueError:
            continue
        ts = start.timestamp()
        if now_ts - 3600 <= ts <= horizon:
            title = str(ev.get("SUMMARY", ("(no title)", ""))[0]).replace("\\,", ",")[:120]
            loc = str(ev.get("LOCATION", ("", ""))[0]).replace("\\,", ",")[:80]
            res.append((ts, title, loc, "RRULE" in ev))
    res.sort()
    return res[:25]


async def calendar_text_for(uid):
    """Upcoming events for the model, refreshed at most once a minute."""
    row = await db(store().get_kv, uid, "calendar")
    url = (row.get("data") or "").strip()
    if not url:
        return ""
    cached = _cal_cache.get(uid)
    if cached and time.time() - cached[0] < 60 and cached[2] == url:
        return cached[1]
    import httpx
    try:
        async with httpx.AsyncClient(timeout=12) as c:
            r = await c.get(url)
        if r.status_code != 200:
            return ""
        events = ics_events(r.text, time.time())
    except Exception:
        return ""
    import datetime as _dt
    lines = []
    for ts, title, loc, rep in events:
        when = _dt.datetime.fromtimestamp(ts, _dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        lines.append("- " + when + ": " + title + (" @ " + loc if loc else "") + (" (repeats)" if rep else ""))
    text = ("Upcoming events in the user's calendar (next 7 days):\n" + "\n".join(lines)) if lines else "The user's calendar has no events in the next 7 days."
    _cal_cache[uid] = (time.time(), text, url)
    return text


class CalendarIn(BaseModel):
    url: str = Field(max_length=2000)


@app.put("/api/calendar")
async def calendar_set(req: CalendarIn, http_request: Request):
    uid, _ = await auth_user(http_request)
    u = req.url.strip()
    if u and not u.startswith("https://"):
        raise HTTPException(status_code=400, detail="Paste the secret iCal address (it starts with https://).")
    await db(store().put_kv, uid, "calendar", u)
    notify_user(uid)
    _cal_cache.pop(uid, None)
    return {"ok": True}


@app.get("/api/calendar")
async def calendar_get(http_request: Request):
    uid, _ = await auth_user(http_request)
    row = await db(store().get_kv, uid, "calendar")
    return {"set": bool((row.get("data") or "").strip())}


async def calendar_for_request(http_request):
    token = bearer(http_request)
    if not token:
        return ""
    try:
        user = await db(store().user_for_token, token)
        return (await calendar_text_for(user[0])) if user else ""
    except Exception:
        return ""


_listeners = {}  # account id -> set of waiting channels (one per open device)


def notify_user(uid):
    """Tells every open device of this account that something changed."""
    for q in list(_listeners.get(uid, ())):
        try:
            q.put_nowait(1)
        except asyncio.QueueFull:
            pass


@app.get("/api/events")
async def events_stream(http_request: Request):
    """A live channel: the server sends 'changed' the moment another device saves something."""
    uid, _ = await auth_user(http_request)
    bucket = _listeners.setdefault(uid, set())
    if len(bucket) >= 6:
        raise HTTPException(status_code=429, detail="Too many open devices.")
    q = asyncio.Queue(maxsize=8)
    bucket.add(q)

    async def gen():
        try:
            yield b"retry: 3000\n\n"
            while True:
                try:
                    await asyncio.wait_for(q.get(), timeout=25)
                    while not q.empty():
                        q.get_nowait()
                    yield b"data: changed\n\n"
                except asyncio.TimeoutError:
                    yield b": keep-alive\n\n"
        finally:
            bucket.discard(q)
            if not bucket:
                _listeners.pop(uid, None)

    return StreamingResponse(gen(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.get("/api/account/me")
async def me(http_request: Request):
    _uid, name = await auth_user(http_request)
    return {"username": name}


@app.get("/api/chats")
async def chats_list(http_request: Request):
    uid, _ = await auth_user(http_request)
    return {"chats": await db(store().list_chats, uid), "deleted": await db(store().list_tombstones, uid)}


@app.get("/api/chats/{chat_id}")
async def chats_get(chat_id: str, http_request: Request):
    uid, _ = await auth_user(http_request)
    chat = await db(store().get_chat, uid, chat_id)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat not found.")
    return chat


@app.put("/api/chats/{chat_id}")
async def chats_put(chat_id: str, req: ChatPut, http_request: Request):
    uid, _ = await auth_user(http_request)
    await db(store().put_chat, uid, chat_id, req.title, req.data, req.updated)
    notify_user(uid)
    asyncio.create_task(index_chat(uid, chat_id, req.title, req.data))
    return {"ok": True}


@app.delete("/api/chats/{chat_id}")
async def chats_delete(chat_id: str, http_request: Request):
    uid, _ = await auth_user(http_request)
    _deleted = await db(store().delete_chat, uid, chat_id)
    notify_user(uid)
    return {"deleted": _deleted}


@app.post("/api/chats-import")
async def chats_import(req: ChatImport, http_request: Request):
    uid, _ = await auth_user(http_request)
    _n = await db(store().import_chats, uid, req.chats)
    notify_user(uid)
    return {"imported": _n}


@app.get("/api/state/meta")
async def state_meta(http_request: Request):
    uid, _ = await auth_user(http_request)
    row = await db(store().get_state, uid)
    return {"updated": row["updated"] if row else 0}


@app.get("/api/state")
async def state_get(http_request: Request):
    uid, _ = await auth_user(http_request)
    row = await db(store().get_state, uid)
    return {"data": row["data"] if row else None, "updated": row["updated"] if row else None}


@app.put("/api/state")
async def state_put(req: StatePut, http_request: Request):
    uid, _ = await auth_user(http_request)
    await db(store().put_state, uid, req.data)
    notify_user(uid)
    return {"ok": True}


@app.get("/api/storage-check")
async def storage_check():
    """Open this address to see where saved data goes and whether the disk is connected."""
    return await db(store().info)


_NET_HOSTS = [
    "https://supabase.com",
    "https://turso.tech",
    "https://upstash.com",
    "https://neon.tech",
    "https://api.cloudflare.com",
    "https://firestore.googleapis.com",
]
_net_cache = {"t": 0.0, "v": None}


async def _probe(client, url):
    t0 = time.time()
    try:
        r = await client.get(url, follow_redirects=False)
        return {"site": url, "reachable": True, "http_status": r.status_code, "ms": int((time.time() - t0) * 1000)}
    except Exception as exc:
        return {"site": url, "reachable": False, "error": type(exc).__name__, "ms": int((time.time() - t0) * 1000)}


@app.get("/api/net-check")
async def net_check():
    """Which outside services can this server reach? (Any HTTP answer counts as reachable.)"""
    import httpx

    now = time.time()
    if _net_cache["v"] is not None and now - _net_cache["t"] < 60:
        return _net_cache["v"]
    async with httpx.AsyncClient(timeout=6) as client:
        results = await asyncio.gather(*[_probe(client, u) for u in _NET_HOSTS])
    v = {"results": results}
    _net_cache["t"], _net_cache["v"] = now, v
    return v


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
