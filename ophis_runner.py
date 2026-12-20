"""Run ONE Ophis turn in a fresh, isolated process.

Input (JSON on stdin):  {"text": str, "state": str, "extra": dict|None, "ai_allowed": bool}
Output (JSON on stdout): {"reply", "state", "ai_attempted", "used", "seconds"}

A fresh process + a fresh temp folder for every message means visitors can never
see or overwrite each other's memory. The user's memory travels with each request
(the same JSON the browser already keeps), and nothing is kept on the server.
"""
import io
import json
import os
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

MAX_STATE_CHARS = 3_000_000
MAX_FILES = 60


def _safe_join(base, rel):
    """Join rel under base; refuse anything that tries to escape (untrusted input)."""
    if not isinstance(rel, str) or not rel or os.path.isabs(rel) or "\x00" in rel:
        return None
    p = os.path.normpath(os.path.join(base, rel))
    if p != base and not p.startswith(base + os.sep):
        return None
    return p


def restore_state(state_json, state_dir, work):
    if not state_json:
        return
    try:
        files = json.loads(state_json)
    except ValueError:
        return
    if not isinstance(files, dict):
        return
    for n, (rel, txt) in enumerate(files.items()):
        if n >= MAX_FILES or not isinstance(txt, str):
            break
        if rel.startswith("__cwd__/"):
            p = _safe_join(work, rel[8:])
        else:
            p = _safe_join(state_dir, rel)
        if not p:
            continue
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(txt)


def dump_state(state_dir, work):
    out = {}
    for root, _dirs, files in os.walk(state_dir):
        for f in files:
            p = os.path.join(root, f)
            try:
                with open(p, encoding="utf-8") as fh:
                    out[os.path.relpath(p, state_dir)] = fh.read()
            except Exception:
                pass
    for fn in os.listdir(work):
        fp = os.path.join(work, fn)
        if fn.endswith(".json") and os.path.isfile(fp):
            try:
                with open(fp, encoding="utf-8") as fh:
                    out["__cwd__/" + fn] = fh.read()
            except Exception:
                pass
    s = json.dumps(out, ensure_ascii=False)
    if len(s) > MAX_STATE_CHARS and "state.json" in out:
        s = json.dumps({"state.json": out["state.json"]}, ensure_ascii=False)
    return s


def run_turn(req):
    t0 = time.time()
    real_stdout = sys.stdout
    sys.stdout = sys.stderr  # the engine must never pollute our JSON output
    work = tempfile.mkdtemp(prefix="ophis_")
    state_dir = os.path.join(work, ".ophis")
    os.makedirs(state_dir)
    os.chdir(work)
    os.environ["OPHIS_STATE_FILE"] = os.path.join(state_dir, "state.json")
    key = os.environ.get("GAPGPT_API_KEY", "").strip()
    if key:
        os.environ["OPHIS_OPENAI_API_KEY"] = key

    flags = {"ai_attempted": False, "used": False}
    extra = req.get("extra") if isinstance(req.get("extra"), dict) else None
    ai_allowed = bool(req.get("ai_allowed", True))
    fake = os.environ.get("OPHIS_TEST_FAKE_AI")  # used only by automated tests
    real_urlopen = urllib.request.urlopen

    def patched(r, data=None, timeout=None, **kw):
        url = r if isinstance(r, str) else r.full_url
        if url.endswith("/chat/completions"):
            flags["ai_attempted"] = True
            if not ai_allowed:
                raise urllib.error.URLError("rate limited")
            body = data if data is not None else (None if isinstance(r, str) else r.data)
            if extra and body:
                payload = json.loads(body.decode("utf-8") if isinstance(body, bytes) else body)
                users = [m for m in payload.get("messages", []) if m.get("role") == "user"]
                if users:
                    msg = users[-1]
                    text = str(msg.get("content", ""))
                    if extra.get("image"):
                        msg["content"] = [{"type": "text", "text": text},
                                          {"type": "image_url", "image_url": {"url": str(extra["image"])}}]
                    else:
                        msg["content"] = text + "\n\nAttached file " + str(extra.get("name", "")) + ":\n" + str(extra.get("text", ""))
                    body = json.dumps(payload).encode("utf-8")
                    flags["used"] = True
            if fake:
                flags["last_body"] = body.decode("utf-8") if isinstance(body, bytes) else str(body)
                return _FakeResp(json.dumps({"choices": [{"message": {"role": "assistant", "content": fake}}]}).encode())
            hdrs = {} if isinstance(r, str) else dict(r.header_items())
            r = urllib.request.Request(url, data=body, headers=hdrs, method="POST")
            return real_urlopen(r, timeout=timeout, **kw)
        return real_urlopen(r, data=data, timeout=timeout, **kw)

    class _FakeResp(io.BytesIO):
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    urllib.request.urlopen = patched
    try:
        restore_state(req.get("state", ""), state_dir, work)
        import ophis_ai_level100 as M
        # Same adjustments the browser version used: no extra provider probing,
        # and at most one retry on failure.
        M.Level59ModelSwitcher.call_model = staticmethod(
            lambda profile, prompt, system_prompt="": {"status": "error", "error": "disabled"})
        M.OfflineFallbackManager.MAX_RETRIES = 1
        bot = M.Ophis()
        try:
            reply = str(bot.handle(str(req.get("text", ""))))
        except Exception as e:
            reply = "Error: " + type(e).__name__ + ": " + str(e)
        state = dump_state(state_dir, work)
    finally:
        urllib.request.urlopen = real_urlopen
        sys.stdout = real_stdout
        os.chdir("/")
        shutil.rmtree(work, ignore_errors=True)
    res = {"reply": reply, "state": state, "ai_attempted": flags["ai_attempted"],
           "used": flags["used"], "seconds": round(time.time() - t0, 3)}
    if fake and "last_body" in flags:
        res["_test_body"] = flags["last_body"]
    return res


def serve():
    """Warm mode: import the engine ONCE, then fork a fresh child for every request.
    The child gets its own copy of memory, so users stay isolated, but nobody pays
    the slow engine start-up again."""
    import ophis_ai_level100  # noqa: F401  (preload)
    out = sys.stdout
    out.write(json.dumps({"ready": True}) + "\n")
    out.flush()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        out.flush()
        r_fd, w_fd = os.pipe()
        pid = os.fork()
        if pid == 0:
            os.close(r_fd)
            try:
                result = run_turn(json.loads(line))
            except BaseException as exc:
                result = {"reply": "Error: " + type(exc).__name__, "state": "", "ai_attempted": False, "used": False, "seconds": 0}
            with os.fdopen(w_fd, "wb") as w:
                w.write(json.dumps(result, ensure_ascii=False).encode("utf-8"))
            os._exit(0)
        os.close(w_fd)
        with os.fdopen(r_fd, "rb") as rd:
            data = rd.read()
        os.waitpid(pid, 0)
        text = data.decode("utf-8") if data else json.dumps(
            {"reply": "Error: engine crashed", "state": "", "ai_attempted": False, "used": False, "seconds": 0})
        out.write(text + "\n")
        out.flush()


if __name__ == "__main__":
    if "--serve" in sys.argv:
        serve()
        sys.exit(0)
    try:
        request = json.loads(sys.stdin.read() or "{}")
        result = run_turn(request)
    except Exception as exc:  # never crash silently
        result = {"reply": "Error: " + type(exc).__name__, "state": "", "ai_attempted": False, "used": False, "seconds": 0}
    sys.stdout.write(json.dumps(result, ensure_ascii=False))
