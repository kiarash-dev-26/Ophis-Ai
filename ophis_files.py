"""Turns a model answer like  [[FILE:report.docx]] ... [[/FILE]]  into a real file to download.

Files live only in memory for a short time, are tied to the visitor's address, and are never
written to the data disk. Supported: documents (docx, pdf, xlsx, pptx), text and data (txt, md, html, csv, json, xml, yaml)
and source code (py, js, ts, jsx, tsx, css, sh, sql, java, cpp, c, go, rs, php, rb, ...).
"""
import csv
import os
import io
import json
import re
import secrets
import time
from collections import deque

FORMATS = {
    "txt": "text/plain; charset=utf-8",
    "md": "text/markdown; charset=utf-8",
    "html": "text/html; charset=utf-8",
    "csv": "text/csv; charset=utf-8",
    "json": "application/json; charset=utf-8",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "pdf": "application/pdf",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "py": "text/x-python; charset=utf-8",
    "js": "text/javascript; charset=utf-8",
    "ts": "text/plain; charset=utf-8",
    "css": "text/css; charset=utf-8",
    "sh": "text/x-shellscript; charset=utf-8",
    "xml": "application/xml; charset=utf-8",
    "yaml": "text/yaml; charset=utf-8",
    "yml": "text/yaml; charset=utf-8",
    "sql": "text/plain; charset=utf-8",
    "java": "text/plain; charset=utf-8",
    "cpp": "text/plain; charset=utf-8",
    "c": "text/plain; charset=utf-8",
    "go": "text/plain; charset=utf-8",
    "rs": "text/plain; charset=utf-8",
    "php": "text/plain; charset=utf-8",
    "rb": "text/plain; charset=utf-8",
    "jsx": "text/javascript; charset=utf-8",
    "tsx": "text/plain; charset=utf-8",
    "ini": "text/plain; charset=utf-8",
    "log": "text/plain; charset=utf-8",
    "py": "text/x-python; charset=utf-8",
    "js": "text/javascript; charset=utf-8",
    "sh": "text/x-shellscript; charset=utf-8",
    "sql": "application/sql; charset=utf-8",
    "yaml": "text/yaml; charset=utf-8",
    "xml": "application/xml; charset=utf-8",
    "css": "text/css; charset=utf-8",
    "java": "text/plain; charset=utf-8",
    "cpp": "text/plain; charset=utf-8",
    "go": "text/plain; charset=utf-8",
}
TEXT_EXT = set(FORMATS) - {"docx", "pdf", "xlsx", "pptx"}
MAX_BYTES = 5 * 1024 * 1024
TTL = 600  # seconds a file stays downloadable
PER_DAY = 20  # files per visitor per day
MAX_STORED = 200  # files kept in memory at once

MARK = re.compile(r"\[\[FILE:([A-Za-z0-9_\-]{1,60})\.([a-z]{2,4})\]\]\s*\n?(.*?)\[\[/FILE\]\]", re.S)
HINT = re.compile(r"فایل|دانلود|file|download|docx|pdf|xlsx|excel|pptx|powerpoint|csv|word|ورد|اکسل|پاورپوینت|code|script|python|پایتون|کد|اسکریپت|\\.py|ファイル|ダウンロード|コード|スクリプト|エクセル|パワーポイント", re.I)
INSTRUCTION = (
    "If the user asks for a downloadable file, write the complete file content between markers "
    "exactly like this: [[FILE:name.ext]] then the content, then [[/FILE]]. Use one of: "
    + ", ".join(FORMATS) + ". Keep names short and in English letters. Outside the markers, write a "
    "short sentence about the file. For slides (pptx) put each slide after a line with ---; the first "
    "line of a slide is its title. For tables (xlsx, csv) put one row per line and separate cells with |."
)

_files = {}  # id -> {"ip", "name", "ext", "data", "t"}
_daily = {}  # ip -> deque of times


class FileError(Exception):
    pass


def wants_file(text):
    return bool(HINT.search(text or ""))


def _rows(text):
    return [[c.strip() for c in ln.split("|")] for ln in text.splitlines() if ln.strip()]


def _docx(text):
    import docx
    d = docx.Document()
    for ln in text.splitlines():
        if ln.startswith("# "):
            d.add_heading(ln[2:], level=1)
        elif ln.startswith("## "):
            d.add_heading(ln[3:], level=2)
        elif ln.strip():
            d.add_paragraph(ln)
    out = io.BytesIO()
    d.save(out)
    return out.getvalue()


def _xlsx(text):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    for row in _rows(text):
        ws.append(row)
    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()


def _pptx(text):
    from pptx import Presentation
    p = Presentation()
    for block in re.split(r"\n\s*---\s*\n", text.strip()):
        lines = [ln for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        s = p.slides.add_slide(p.slide_layouts[1])
        s.shapes.title.text = lines[0].lstrip("# ").strip()
        body = s.placeholders[1].text_frame
        body.text = "\n".join(lines[1:])
    out = io.BytesIO()
    p.save(out)
    return out.getvalue()


FONT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "DejaVuSans.ttf")
_FONT_OK = None


def _register_font():
    """Registers a font that can show non-Latin letters. Returns its name, or None if the file is missing."""
    global _FONT_OK
    if _FONT_OK is None:
        try:
            from reportlab.pdfbase import pdfmetrics
            from reportlab.pdfbase.ttfonts import TTFont
            if os.path.isfile(FONT_FILE):
                pdfmetrics.registerFont(TTFont("OphisSans", FONT_FILE))
                _FONT_OK = "OphisSans"
            else:
                _FONT_OK = ""
        except Exception:
            _FONT_OK = ""
    return _FONT_OK or None


def _shape(line):
    """Joins Arabic-script letters correctly and puts right-to-left text in the right order (if the helper libraries exist)."""
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
    except ImportError:
        return line
    return get_display(arabic_reshaper.reshape(line))


def _pdf(text):
    import os as _os
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.enums import TA_RIGHT, TA_LEFT
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
    from xml.sax.saxutils import escape
    out = io.BytesIO()
    font = _register_font()
    base = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=base["BodyText"], fontName=font or "Helvetica", fontSize=11, leading=16)
    head = ParagraphStyle("head", parent=base["Heading1"], fontName=font or "Helvetica-Bold")
    flow = []
    for ln in text.splitlines():
        is_head = ln.startswith("# ")
        content = ln[2:] if is_head else ln
        rtl = bool(re.search(r"[\u0600-\u06FF]", content))
        shown = _shape(content) if font else content
        style = head if is_head else body
        if rtl:
            style = ParagraphStyle("rtl", parent=style, alignment=TA_RIGHT)
        flow.append(Paragraph(escape(shown) or "&nbsp;", style))
        flow.append(Spacer(1, 4))
    SimpleDocTemplate(out, pagesize=A4).build(flow or [Paragraph("&nbsp;", body)])
    return out.getvalue()


def build(ext, text):
    if ext not in FORMATS:
        raise FileError("unsupported format")
    try:
        if ext in TEXT_EXT:
            data = text.encode("utf-8-sig")
        elif ext == "docx":
            data = _docx(text)
        elif ext == "xlsx":
            data = _xlsx(text)
        elif ext == "pptx":
            data = _pptx(text)
        else:
            data = _pdf(text)
    except ImportError:
        raise FileError(ext + " is not installed on the server yet")
    if len(data) > MAX_BYTES:
        raise FileError("file is too large")
    return data


def _prune(now):
    for k in [k for k, v in _files.items() if now - v["t"] > TTL]:
        del _files[k]
    while len(_files) > MAX_STORED:
        _files.pop(next(iter(_files)))


def extract(reply, ip, now=None):
    """Build every [[FILE]] block in the answer. Returns (new_answer, file_count).
    Each block becomes a download link; a failed block becomes a short apology."""
    now = now or time.time()
    _prune(now)
    count = 0

    def repl(m):
        nonlocal count
        name, ext, body = m.group(1), m.group(2).lower(), m.group(3)
        q = _daily.setdefault(ip, deque())
        while q and q[0] <= now - 86400:
            q.popleft()
        if len(q) >= PER_DAY:
            return "(Daily file limit reached. Please try again tomorrow.)"
        try:
            data = build(ext, body)
        except FileError as e:
            return "(Could not make " + name + "." + ext + ": " + str(e) + ")"
        q.append(now)
        fid = secrets.token_urlsafe(12)
        _files[fid] = {"ip": ip, "name": name + "." + ext, "ext": ext, "data": data, "t": now}
        count += 1
        return "[Download " + name + "." + ext + "](/api/file/" + fid + ")"

    return MARK.sub(repl, reply or ""), count


def get(fid, ip, now=None):
    now = now or time.time()
    _prune(now)
    f = _files.get(fid)
    if not f or f["ip"] != ip:
        return None
    return f
