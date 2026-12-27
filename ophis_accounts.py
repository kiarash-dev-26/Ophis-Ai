"""Accounts and saved data for Ophis (SQLite, standard library only).

Everything lives in one file, ophis.db, inside the data folder (the Gerdoo disk, /data).
Passwords are never stored: only a salted scrypt hash. Login tokens are stored only as
a SHA-256 hash, so a copy of the database cannot be used to log in.
"""
import base64
import hashlib
import json
import hmac
import os
import re
import secrets
import shutil
import sqlite3
import tempfile
import threading
import time
from contextlib import contextmanager

EMAIL_RE = re.compile(r"[a-z0-9._%+-]{1,64}@[a-z0-9-]{1,63}(\.[a-z0-9-]{1,63})+")  # the account id is the email, in lower case
CHAT_ID_RE = re.compile(r"[A-Za-z0-9_-]{1,64}")
SESSION_DAYS = 365
MAX_SESSIONS_PER_USER = 10


class StoreError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code, self.message = code, message


def _b64(b):
    return base64.b64encode(b).decode("ascii")


def _kdf(kind, password, salt):
    pw = password.encode("utf-8")
    if kind == "scrypt":
        return hashlib.scrypt(pw, salt=salt, n=2**14, r=8, p=1, dklen=32, maxmem=64 * 1024 * 1024)
    return hashlib.pbkdf2_hmac("sha256", pw, salt, 200_000, 32)


def hash_password(password):
    kind = "scrypt" if hasattr(hashlib, "scrypt") else "pbkdf2"
    salt = secrets.token_bytes(16)
    return kind + "$" + _b64(salt) + "$" + _b64(_kdf(kind, password, salt))


def verify_password(password, stored):
    try:
        kind, s, h = stored.split("$")
        return hmac.compare_digest(_kdf(kind, password, base64.b64decode(s)), base64.b64decode(h))
    except Exception:
        return False


_DUMMY = None


def _token_hash(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


class Store:
    def __init__(self, data_dir, max_users=1000, max_chats=500, max_user_bytes=20_000_000, db_soft_limit_mb=800):
        self.max_users, self.max_chats = max_users, max_chats
        self.max_user_bytes, self.soft_limit = max_user_bytes, db_soft_limit_mb * 1024 * 1024
        self.requested = data_dir
        try:
            os.makedirs(data_dir, exist_ok=True)
            probe = os.path.join(data_dir, ".write_test")
            with open(probe, "w") as f:
                f.write("ok")
            os.remove(probe)
            self.dir = data_dir
        except OSError:
            self.dir = os.path.join(tempfile.gettempdir(), "ophis_data")
            os.makedirs(self.dir, exist_ok=True)
        self.mounted = os.path.ismount(self.dir)
        # A small marker file records when this folder was first used. If it survives a
        # redeploy with the same time, the folder really is permanent storage.
        marker = os.path.join(self.dir, ".ophis_marker")
        if not os.path.exists(marker):
            with open(marker, "w") as f:
                f.write(str(time.time()))
        try:
            with open(marker) as f:
                self.marker_time = float(f.read().strip())
        except (OSError, ValueError):
            self.marker_time = os.path.getmtime(marker)
        self.db_path = os.path.join(self.dir, "ophis.db")
        self._lock = threading.Lock()
        with self._conn() as c:
            c.executescript(
                """
                CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY, username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    pw TEXT NOT NULL, created REAL NOT NULL);
                CREATE TABLE IF NOT EXISTS sessions(
                    token_hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL, created REAL NOT NULL, last_used REAL NOT NULL);
                CREATE INDEX IF NOT EXISTS sessions_user ON sessions(user_id);
                CREATE TABLE IF NOT EXISTS chats(
                    user_id INTEGER NOT NULL, id TEXT NOT NULL, title TEXT NOT NULL, data TEXT NOT NULL,
                    updated REAL NOT NULL, PRIMARY KEY(user_id, id));
                CREATE TABLE IF NOT EXISTS shares(
                    token TEXT PRIMARY KEY, user_id INTEGER NOT NULL, chat_id TEXT NOT NULL, created REAL NOT NULL);
                CREATE TABLE IF NOT EXISTS reminders(
                    id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL, text TEXT NOT NULL,
                    due REAL NOT NULL, delivered INTEGER NOT NULL DEFAULT 0);
                CREATE TABLE IF NOT EXISTS push_subs(
                    endpoint TEXT PRIMARY KEY, user_id INTEGER NOT NULL, sub TEXT NOT NULL, created REAL NOT NULL);
                CREATE TABLE IF NOT EXISTS memory(
                    user_id INTEGER PRIMARY KEY, data TEXT NOT NULL, updated REAL NOT NULL);
                CREATE TABLE IF NOT EXISTS kv(
                    user_id INTEGER NOT NULL, k TEXT NOT NULL, data TEXT NOT NULL, updated REAL NOT NULL, PRIMARY KEY(user_id, k));
                CREATE TABLE IF NOT EXISTS one_time(
                    token_hash TEXT PRIMARY KEY, user_id INTEGER NOT NULL, kind TEXT NOT NULL, expires REAL NOT NULL);
                CREATE TABLE IF NOT EXISTS chat_vec(
                    user_id INTEGER NOT NULL, chat_id TEXT NOT NULL, vec TEXT NOT NULL, updated REAL NOT NULL, PRIMARY KEY(user_id, chat_id));
                CREATE TABLE IF NOT EXISTS profile(
                    user_id INTEGER PRIMARY KEY, data TEXT NOT NULL, updated REAL NOT NULL);
                CREATE TABLE IF NOT EXISTS tombstones(
                    user_id INTEGER NOT NULL, id TEXT NOT NULL, deleted REAL NOT NULL, PRIMARY KEY(user_id, id));
                CREATE TABLE IF NOT EXISTS state(
                    user_id INTEGER PRIMARY KEY, data TEXT NOT NULL, updated REAL NOT NULL);
                """
            )
            try:
                c.execute("SELECT repeat FROM reminders LIMIT 1")
            except sqlite3.OperationalError:
                try:
                    c.execute("ALTER TABLE reminders ADD COLUMN repeat TEXT NOT NULL DEFAULT ''")
                except sqlite3.OperationalError:
                    pass

    @contextmanager
    def _conn(self):
        c = sqlite3.connect(self.db_path, timeout=10)
        c.row_factory = sqlite3.Row
        try:
            yield c
            c.commit()
        except Exception:
            c.rollback()
            raise
        finally:
            c.close()

    def _check_space(self):
        size = os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0
        if size > self.soft_limit or shutil.disk_usage(self.dir).free < 20 * 1024 * 1024:
            raise StoreError("disk_full", "Storage is full right now. Please try again later.")

    # ---- accounts ----
    def create_user(self, username, password):
        username = (username or "").strip().lower()
        if len(username) > 254 or not EMAIL_RE.fullmatch(username):
            raise StoreError("invalid", "Please enter a valid email address.")
        if not (8 <= len(password or "") <= 128):
            raise StoreError("invalid", "Password must be 8 to 128 characters.")
        self._check_space()
        pw = hash_password(password)  # slow on purpose, done outside the lock
        with self._lock, self._conn() as c:
            if c.execute("SELECT COUNT(*) FROM users").fetchone()[0] >= self.max_users:
                raise StoreError("quota", "Registration is closed for now.")
            try:
                return c.execute("INSERT INTO users(username,pw,created) VALUES(?,?,?)", (username, pw, time.time())).lastrowid
            except sqlite3.IntegrityError:
                raise StoreError("exists", "That username is already taken.")

    def verify_user(self, username, password):
        global _DUMMY
        with self._conn() as c:
            row = c.execute("SELECT id,pw FROM users WHERE username=?", (username or "",)).fetchone()
        if row is None:
            _DUMMY = _DUMMY or hash_password("dummy-password")
            verify_password(password or "", _DUMMY)  # same work, so timing does not reveal who exists
            return None
        return row["id"] if verify_password(password or "", row["pw"]) else None

    def new_session(self, user_id):
        token = secrets.token_urlsafe(32)
        now = time.time()
        with self._lock, self._conn() as c:
            c.execute("INSERT INTO sessions VALUES(?,?,?,?)", (_token_hash(token), user_id, now, now))
            c.execute(
                "DELETE FROM sessions WHERE user_id=? AND token_hash NOT IN "
                "(SELECT token_hash FROM sessions WHERE user_id=? ORDER BY last_used DESC LIMIT ?)",
                (user_id, user_id, MAX_SESSIONS_PER_USER),
            )
        return token

    def user_for_token(self, token):
        if not token or len(token) > 200:
            return None
        h, now = _token_hash(token), time.time()
        with self._lock, self._conn() as c:
            row = c.execute(
                "SELECT s.last_used, u.id, u.username FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.token_hash=?", (h,)
            ).fetchone()
            if row is None:
                return None
            if now - row["last_used"] > SESSION_DAYS * 86400:
                c.execute("DELETE FROM sessions WHERE token_hash=?", (h,))
                return None
            if now - row["last_used"] > 3600:
                c.execute("UPDATE sessions SET last_used=? WHERE token_hash=?", (now, h))
            return (row["id"], row["username"])

    def end_session(self, token):
        with self._lock, self._conn() as c:
            c.execute("DELETE FROM sessions WHERE token_hash=?", (_token_hash(token or ""),))

    # ---- chats ----
    @staticmethod
    def _check_chat(chat_id, title, data):
        if not CHAT_ID_RE.fullmatch(chat_id or ""):
            raise StoreError("invalid", "Bad chat id.")
        if not isinstance(title, str) or not isinstance(data, str) or len(title) > 200 or len(data) > 2_000_000:
            raise StoreError("invalid", "Chat is too large or malformed.")

    def _upsert_chat(self, c, uid, chat_id, title, data, updated, keep_newer=False):
        old = c.execute("SELECT updated, length(data) AS n FROM chats WHERE user_id=? AND id=?", (uid, chat_id)).fetchone()
        if old is not None and keep_newer and old["updated"] >= updated:
            return False
        if old is None and c.execute("SELECT COUNT(*) FROM chats WHERE user_id=?", (uid,)).fetchone()[0] >= self.max_chats:
            raise StoreError("quota", "You reached the maximum number of saved chats.")
        used = c.execute("SELECT COALESCE(SUM(length(data)),0) FROM chats WHERE user_id=?", (uid,)).fetchone()[0]
        if used - (old["n"] if old else 0) + len(data) > self.max_user_bytes:
            raise StoreError("quota", "Your saved chats take too much space. Please delete some.")
        c.execute("DELETE FROM tombstones WHERE user_id=? AND id=?", (uid, chat_id))  # re-created: no longer deleted
        c.execute(
            "INSERT INTO chats(user_id,id,title,data,updated) VALUES(?,?,?,?,?) "
            "ON CONFLICT(user_id,id) DO UPDATE SET title=excluded.title, data=excluded.data, updated=excluded.updated",
            (uid, chat_id, title, data, updated),
        )
        return True

    def put_chat(self, uid, chat_id, title, data, updated=None):
        self._check_chat(chat_id, title, data)
        self._check_space()
        with self._lock, self._conn() as c:
            self._upsert_chat(c, uid, chat_id, title, data, updated or time.time())

    def import_chats(self, uid, chats):
        if not isinstance(chats, list) or len(chats) > 200:
            raise StoreError("invalid", "Too many chats at once.")
        total = 0
        for ch in chats:
            if not isinstance(ch, dict):
                raise StoreError("invalid", "Malformed chat.")
            self._check_chat(str(ch.get("id", "")), ch.get("title", ""), ch.get("data", ""))
            total += len(ch["data"])
        if total > 5_000_000:
            raise StoreError("invalid", "Too much data at once.")
        self._check_space()
        n = 0
        with self._lock, self._conn() as c:
            for ch in chats:
                upd = ch.get("updated")
                upd = float(upd) if isinstance(upd, (int, float)) else time.time()
                n += 1 if self._upsert_chat(c, uid, str(ch["id"]), ch["title"], ch["data"], upd, keep_newer=True) else 0
        return n

    def recall(self, uid, words, limit=3):
        """Past chats of this account that contain the words. Returns the best matches with a short excerpt."""
        words = [w.lower() for w in dict.fromkeys(words) if w][:6]
        if not words:
            return []
        score = " + ".join("(instr(lower(data), ?)>0)" for _ in words)
        sql = (f"SELECT id, title, updated, ({score}) AS hits FROM chats "
               f"WHERE user_id=? AND ({score})>0 ORDER BY hits DESC, updated DESC LIMIT ?")
        with self._conn() as c:
            rows = c.execute(sql, words + [uid] + words + [limit]).fetchall()
            out = []
            for r in rows:
                data = c.execute("SELECT data FROM chats WHERE user_id=? AND id=?", (uid, r["id"])).fetchone()["data"]
                try:
                    msgs = json.loads(data).get("msgs", [])
                except (ValueError, AttributeError):
                    msgs = []
                text = "\n".join(f"{m.get('role', '')}: {m.get('content', '')}" for m in msgs if isinstance(m, dict) and isinstance(m.get("content"), str))
                low = text.lower()
                pos = min([low.find(w) for w in words if low.find(w) >= 0] or [0])
                snippet = text[max(0, pos - 200): pos + 400]
                out.append({"id": r["id"], "title": r["title"], "updated": r["updated"], "hits": r["hits"], "snippet": snippet})
        return out

    # ---- account settings ----
    def change_password(self, uid, old, new, keep_token=None):
        if not (8 <= len(new or "") <= 128):
            raise StoreError("invalid", "The new password must be 8 to 128 characters.")
        with self._conn() as c:
            row = c.execute("SELECT pw FROM users WHERE id=?", (uid,)).fetchone()
        if row is None or not verify_password(old or "", row["pw"]):
            raise StoreError("invalid", "The current password is wrong.")
        pw = hash_password(new)
        with self._lock, self._conn() as c:
            c.execute("UPDATE users SET pw=? WHERE id=?", (pw, uid))
            # changing the password never signs anyone out; "Sign out everywhere" does that when you want it

    def logout_all(self, uid):
        with self._lock, self._conn() as c:
            c.execute("DELETE FROM sessions WHERE user_id=?", (uid,))

    def delete_account(self, uid, password):
        with self._conn() as c:
            row = c.execute("SELECT pw FROM users WHERE id=?", (uid,)).fetchone()
        if row is None or not verify_password(password or "", row["pw"]):
            raise StoreError("invalid", "The password is wrong.")
        with self._lock, self._conn() as c:
            for table in ("sessions", "chats", "tombstones", "state", "profile", "chat_vec"):
                c.execute(f"DELETE FROM {table} WHERE user_id=?", (uid,))
            c.execute("DELETE FROM users WHERE id=?", (uid,))

    def get_kv(self, uid, key):
        with self._conn() as c:
            r = c.execute("SELECT data, updated FROM kv WHERE user_id=? AND k=?", (uid, key)).fetchone()
        return {"data": r["data"], "updated": r["updated"]} if r else {"data": "", "updated": 0}

    def put_kv(self, uid, key, data, updated=None):
        if not isinstance(data, str) or len(data) > 60000:
            raise StoreError("invalid", "This data is too large.")
        with self._lock, self._conn() as c:
            c.execute("INSERT INTO kv(user_id,k,data,updated) VALUES(?,?,?,?) ON CONFLICT(user_id,k) DO UPDATE SET data=excluded.data, updated=excluded.updated WHERE excluded.updated >= kv.updated",
                      (uid, key, data, updated or time.time()))

    def get_profile(self, uid):
        with self._conn() as c:
            r = c.execute("SELECT data FROM profile WHERE user_id=?", (uid,)).fetchone()
        return r["data"] if r else ""

    def put_profile(self, uid, text):
        if not isinstance(text, str) or len(text) > 1000:
            raise StoreError("invalid", "The profile can be up to 1000 characters.")
        with self._lock, self._conn() as c:
            c.execute("INSERT INTO profile(user_id,data,updated) VALUES(?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated=excluded.updated",
                      (uid, text.strip(), time.time()))

    # ---- sharing a chat with a link (read-only) ----
    def create_share(self, uid, chat_id):
        if self.get_chat(uid, chat_id) is None:
            raise StoreError("invalid", "Chat not found.")
        token = secrets.token_urlsafe(18)
        with self._lock, self._conn() as c:
            c.execute("INSERT INTO shares(token,user_id,chat_id,created) VALUES(?,?,?,?)", (token, uid, chat_id, time.time()))
        return token

    def get_shared(self, token):
        with self._conn() as c:
            r = c.execute("SELECT s.chat_id, s.user_id FROM shares s WHERE s.token=?", (token,)).fetchone()
        if r is None:
            return None
        chat = self.get_chat(r["user_id"], r["chat_id"])
        if chat is None:
            return None
        try:
            msgs = json.loads(chat["data"]).get("msgs", [])
        except (ValueError, AttributeError):
            msgs = []
        clean = [{"role": m.get("role", ""), "content": m.get("content", "")} for m in msgs
                 if isinstance(m, dict) and isinstance(m.get("content"), str)]
        return {"title": chat["title"], "messages": clean}

    # ---- reminders ----
    def add_reminder(self, uid, text, due, repeat=""):
        text = (text or "").strip()
        if not text or len(text) > 300:
            raise StoreError("invalid", "The reminder text must be 1 to 300 characters.")
        if repeat not in ("", "daily", "weekly"):
            raise StoreError("invalid", "Repeat must be none, daily or weekly.")
        with self._lock, self._conn() as c:
            n = c.execute("SELECT COUNT(*) FROM reminders WHERE user_id=? AND delivered=0", (uid,)).fetchone()[0]
            if n >= 50:
                raise StoreError("quota", "You have too many open reminders.")
            c.execute("INSERT INTO reminders(user_id,text,due,repeat) VALUES(?,?,?,?)", (uid, text, due, repeat))

    def due_for_push(self, now):
        """Reminders whose time has come, for every account (used by the background sender)."""
        with self._conn() as c:
            return [dict(r) for r in c.execute("SELECT id,user_id,text,due,repeat FROM reminders WHERE delivered=0 AND due<=? LIMIT 200", (now,))]

    def finish_reminder(self, rid, repeat, due):
        """A repeating reminder moves to its next time; a one-time reminder is marked as done."""
        step = {"daily": 86400, "weekly": 7 * 86400}.get(repeat or "")
        with self._lock, self._conn() as c:
            if step:
                nxt = due + step
                while nxt < time.time():
                    nxt += step
                c.execute("UPDATE reminders SET due=? WHERE id=?", (nxt, rid))
            else:
                c.execute("UPDATE reminders SET delivered=1 WHERE id=?", (rid,))

    def save_push_sub(self, uid, sub):
        import json as _j
        ep = str(sub.get("endpoint", ""))
        if not ep.startswith("https://") or len(ep) > 1000:
            raise StoreError("invalid", "This notification subscription is not valid.")
        with self._lock, self._conn() as c:
            c.execute("INSERT OR REPLACE INTO push_subs(endpoint,user_id,sub,created) VALUES(?,?,?,?)", (ep, uid, _j.dumps(sub), time.time()))

    def push_subs(self, uid):
        import json as _j
        with self._conn() as c:
            return [_j.loads(r["sub"]) for r in c.execute("SELECT sub FROM push_subs WHERE user_id=?", (uid,))]

    def drop_push_sub(self, endpoint):
        with self._lock, self._conn() as c:
            c.execute("DELETE FROM push_subs WHERE endpoint=?", (endpoint,))

    def list_reminders(self, uid):
        with self._conn() as c:
            return [dict(r) for r in c.execute("SELECT id,text,due,delivered FROM reminders WHERE user_id=? ORDER BY due", (uid,))]

    def due_reminders(self, uid, now):
        """Returns the reminders that are due now and marks them as delivered (so they show once)."""
        with self._lock, self._conn() as c:
            rows = [dict(r) for r in c.execute("SELECT id,text,due,repeat FROM reminders WHERE user_id=? AND delivered=0 AND due<=?", (uid, now))]
            for r in rows:
                if r.get("repeat"):  # a repeating reminder moves on to its next time
                    step = {"daily": 86400, "weekly": 7 * 86400}[r["repeat"]]
                    nxt = r["due"] + step
                    while nxt < now:
                        nxt += step
                    c.execute("UPDATE reminders SET due=? WHERE id=?", (nxt, r["id"]))
                else:
                    c.execute("UPDATE reminders SET delivered=1 WHERE id=?", (r["id"],))
            c.execute("DELETE FROM reminders WHERE user_id=? AND delivered=1 AND due<?", (uid, now - 7 * 86400))
        return rows

    def delete_reminder(self, uid, rid):
        with self._lock, self._conn() as c:
            return c.execute("DELETE FROM reminders WHERE user_id=? AND id=?", (uid, rid)).rowcount > 0

    # ---- long-term memory summary ----
    def get_memory(self, uid):
        with self._conn() as c:
            r = c.execute("SELECT data, updated FROM memory WHERE user_id=?", (uid,)).fetchone()
        return dict(r) if r else {"data": "", "updated": 0}

    def put_memory(self, uid, text):
        with self._lock, self._conn() as c:
            c.execute("INSERT INTO memory(user_id,data,updated) VALUES(?,?,?) ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated=excluded.updated",
                      (uid, text[:2000], time.time()))

    def counts(self):
        with self._conn() as c:
            return {"users": c.execute("SELECT COUNT(*) FROM users").fetchone()[0],
                    "chats": c.execute("SELECT COUNT(*) FROM chats").fetchone()[0],
                    "sessions": c.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]}

    def list_users(self, limit=50):
        with self._conn() as c:
            rows = c.execute("SELECT u.id, u.username, u.created, (SELECT COUNT(*) FROM chats h WHERE h.user_id=u.id) AS chats FROM users u ORDER BY u.created DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]

    # ---- email links: verify the address, reset the password (the link works once) ----
    def make_link_token(self, uid, kind, minutes):
        token = secrets.token_urlsafe(24)
        with self._lock, self._conn() as c:
            c.execute("DELETE FROM one_time WHERE user_id=? AND kind=?", (uid, kind))
            c.execute("INSERT INTO one_time(token_hash,user_id,kind,expires) VALUES(?,?,?,?)",
                      (_token_hash(token), uid, kind, time.time() + minutes * 60))
        return token

    def use_link_token(self, token, kind):
        h = _token_hash(token or "")
        with self._lock, self._conn() as c:
            r = c.execute("SELECT user_id, expires FROM one_time WHERE token_hash=? AND kind=?", (h, kind)).fetchone()
            c.execute("DELETE FROM one_time WHERE token_hash=?", (h,))
        if r is None or r["expires"] < time.time():
            return None
        return r["user_id"]

    def user_by_email(self, email):
        with self._conn() as c:
            r = c.execute("SELECT id, username FROM users WHERE username=?", ((email or "").strip().lower(),)).fetchone()
        return (r["id"], r["username"]) if r else None

    def set_password(self, uid, new):
        if not (8 <= len(new or "") <= 128):
            raise StoreError("invalid", "The new password must be 8 to 128 characters.")
        pw = hash_password(new)
        with self._lock, self._conn() as c:
            c.execute("UPDATE users SET pw=? WHERE id=?", (pw, uid))
            c.execute("DELETE FROM sessions WHERE user_id=?", (uid,))

    def is_verified(self, uid):
        with self._conn() as c:
            return c.execute("SELECT 1 FROM one_time WHERE user_id=? AND kind='verified'", (uid,)).fetchone() is not None

    def mark_verified(self, uid):
        with self._lock, self._conn() as c:
            c.execute("INSERT OR REPLACE INTO one_time(token_hash,user_id,kind,expires) VALUES(?,?,?,?)",
                      ("verified:" + str(uid), uid, "verified", 1e12))

    def uid_for_email_login(self, email):
        """Finds the account for this email, or creates one (used by Google sign-in). Returns the user id."""
        email = (email or "").strip().lower()
        found = self.user_by_email(email)
        if found:
            return found[0]
        return self.create_user(email, secrets.token_urlsafe(24))

    def put_vec(self, uid, chat_id, vec):
        import json as _j
        with self._lock, self._conn() as c:
            c.execute("INSERT OR REPLACE INTO chat_vec(user_id,chat_id,vec,updated) VALUES(?,?,?,?)", (uid, chat_id, _j.dumps(vec), time.time()))

    def all_vecs(self, uid, limit=400):
        import json as _j
        with self._conn() as c:
            rows = c.execute("SELECT chat_id, vec FROM chat_vec WHERE user_id=? ORDER BY updated DESC LIMIT ?", (uid, limit)).fetchall()
        return [(r["chat_id"], _j.loads(r["vec"])) for r in rows]

    def set_suspended(self, uid, on):
        with self._lock, self._conn() as c:
            if on:
                c.execute("INSERT OR REPLACE INTO one_time(token_hash,user_id,kind,expires) VALUES(?,?,?,?)", ("suspended:" + str(uid), uid, "suspended", 1e12))
                c.execute("DELETE FROM sessions WHERE user_id=?", (uid,))
            else:
                c.execute("DELETE FROM one_time WHERE user_id=? AND kind='suspended'", (uid,))

    def is_suspended(self, uid):
        with self._conn() as c:
            return c.execute("SELECT 1 FROM one_time WHERE user_id=? AND kind='suspended'", (uid,)).fetchone() is not None

    def delete_user_by_admin(self, uid):
        with self._lock, self._conn() as c:
            for table in ("sessions", "chats", "tombstones", "state", "profile", "chat_vec", "one_time", "reminders", "push_subs", "memory", "kv", "shares"):
                try:
                    c.execute(f"DELETE FROM {table} WHERE user_id=?", (uid,))
                except sqlite3.OperationalError:
                    pass
            c.execute("DELETE FROM users WHERE id=?", (uid,))

    def search_vec_ids(self, uid, qv, limit=8):
        import math as _m
        scored = []
        for cid, v in self.all_vecs(uid):
            dot = sum(x * y for x, y in zip(qv, v))
            n = (_m.sqrt(sum(x * x for x in qv)) or 1) * (_m.sqrt(sum(y * y for y in v)) or 1)
            scored.append((dot / n, cid))
        scored.sort(reverse=True)
        return [(cid, round(s, 3)) for s, cid in scored[:limit] if s >= 0.25]

    def recent_excerpts(self, uid, limit=3):
        """The latest chats of this account, with the start of each conversation (for 'what did we talk about before?')."""
        with self._conn() as c:
            rows = c.execute("SELECT id, title, updated, data FROM chats WHERE user_id=? ORDER BY updated DESC LIMIT ?", (uid, limit)).fetchall()
        out = []
        for r in rows:
            try:
                msgs = json.loads(r["data"]).get("msgs", [])
            except (ValueError, AttributeError):
                msgs = []
            text = "\n".join(f"{m.get('role', '')}: {m.get('content', '')}" for m in msgs if isinstance(m, dict) and isinstance(m.get("content"), str))
            out.append({"id": r["id"], "title": r["title"], "updated": r["updated"], "hits": 0, "snippet": text[:700]})
        return out

    def list_chats(self, uid):
        with self._conn() as c:
            return [dict(r) for r in c.execute("SELECT id,title,updated FROM chats WHERE user_id=? ORDER BY updated DESC", (uid,))]

    def get_chat(self, uid, chat_id):
        with self._conn() as c:
            r = c.execute("SELECT id,title,data,updated FROM chats WHERE user_id=? AND id=?", (uid, chat_id)).fetchone()
        return dict(r) if r else None

    def delete_chat(self, uid, chat_id):
        """Deletes the chat and remembers that it was deleted, so every other device removes it too."""
        with self._lock, self._conn() as c:
            existed = c.execute("DELETE FROM chats WHERE user_id=? AND id=?", (uid, chat_id)).rowcount > 0
            c.execute("DELETE FROM chat_vec WHERE user_id=? AND chat_id=?", (uid, chat_id))
            c.execute("INSERT OR REPLACE INTO tombstones(user_id,id,deleted) VALUES(?,?,?)", (uid, chat_id, time.time()))
            c.execute("DELETE FROM tombstones WHERE deleted < ?", (time.time() - 90 * 86400,))
            return existed

    def list_tombstones(self, uid):
        with self._conn() as c:
            return [r["id"] for r in c.execute("SELECT id FROM tombstones WHERE user_id=?", (uid,))]

    # ---- Ophis memory (notes, goals ...) per account ----
    def put_state(self, uid, data):
        if not isinstance(data, str) or len(data) > 3_000_000:
            raise StoreError("invalid", "Memory data is too large.")
        self._check_space()
        with self._lock, self._conn() as c:
            c.execute(
                "INSERT INTO state(user_id,data,updated) VALUES(?,?,?) "
                "ON CONFLICT(user_id) DO UPDATE SET data=excluded.data, updated=excluded.updated",
                (uid, data, time.time()),
            )

    def get_state(self, uid):
        with self._conn() as c:
            r = c.execute("SELECT data,updated FROM state WHERE user_id=?", (uid,)).fetchone()
        return dict(r) if r else None

    def info(self):
        size = os.path.getsize(self.db_path) if os.path.exists(self.db_path) else 0
        return {
            "folder": self.dir,
            "wanted_folder": self.requested,
            "using_wanted_folder": self.dir == self.requested,
            "is_separate_disk": self.mounted,
            "folder_first_used_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(self.marker_time)),
            "folder_age_hours": round((time.time() - self.marker_time) / 3600, 2),
            "database_mb": round(size / 1048576, 2),
            "free_mb": int(shutil.disk_usage(self.dir).free / 1048576),
        }
