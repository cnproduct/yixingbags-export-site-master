#!/usr/bin/env python3
"""
Isolated B2B Inquiry Backend & Clean-URL Dev Server for
Dingxing Yixing Luggage & Bags Co., Ltd. (YIXING BAGS / pufferbagsoem.com).

Strict Zero-Template-Leakage compliance:
- Never hardcodes any inquiry email or foreign fallback.
- Loads target_email strictly from data/site_content.json or yixing_site_config.json.
- Raises RuntimeError on startup if target_email is missing or empty.
"""
import http.server
import json
import os
import socketserver
import ssl
import sys
import threading
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def resolve_site_root() -> tuple[Path, Path]:
    # Production (/var/www/pufferbagsoem.com) puts server.py at webroot alongside data/ and index.html.
    # Local workspace puts server.py in scripts/ alongside ../site/dist and ../site/data.
    if (BASE_DIR / "index.html").exists() and (BASE_DIR / "data").exists():
        return BASE_DIR, BASE_DIR
    project_root = BASE_DIR.parent
    dist_dir = project_root / "site" / "dist"
    data_dir = project_root / "site" / "data"
    if dist_dir.exists():
        return dist_dir, project_root
    return BASE_DIR, project_root


DIST_DIR, PROJECT_ROOT = resolve_site_root()


def load_site_config() -> dict:
    candidates = [
        DIST_DIR / "data" / "site_content.json",
        PROJECT_ROOT / "site" / "data" / "site_content.json",
        PROJECT_ROOT / "yixing_site_config.json",
        BASE_DIR / "data" / "site_content.json",
    ]
    for path in candidates:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            company = data.get("config") or data.get("company") or data
            email = (company.get("email") or "").strip()
            domain = (company.get("domain") or "").strip()
            brand = (company.get("brand") or "YIXING BAGS").strip()
            if email:
                return {"email": email, "domain": domain, "brand": brand, "source": str(path)}
    raise RuntimeError("FATAL: Official inquiry email missing from site_content.json / site_config.json.")


SITE_CFG = load_site_config()
TARGET_EMAIL = SITE_CFG["email"]
TARGET_DOMAIN = SITE_CFG["domain"]
BRAND_NAME = SITE_CFG["brand"]
DATA_DIR = (DIST_DIR / "data") if (DIST_DIR / "data").exists() else (PROJECT_ROOT / "site" / "data")
DATA_DIR.mkdir(parents=True, exist_ok=True)
INQUIRY_LOG = DATA_DIR / "inquiries.jsonl"


def relay_formsubmit(payload: dict) -> None:
    try:
        relay_body = {
            "name": payload.get("name", ""),
            "email": payload.get("email", ""),
            "sku": payload.get("sku") or payload.get("details") or "",
            "qty": payload.get("qty", ""),
            "message": payload.get("requirements") or payload.get("message") or "",
            "page_url": payload.get("page_url", ""),
            "_subject": f"[{BRAND_NAME} RFQ] Inquiry from {payload.get('name', 'Buyer')}",
            "_template": "table",
        }
        origin_domain = f"https://www.{TARGET_DOMAIN}" if TARGET_DOMAIN else "https://localhost"
        req = urllib.request.Request(
            f"https://formsubmit.co/ajax/{urllib.parse.quote(TARGET_EMAIL)}",
            data=json.dumps(relay_body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Origin": origin_domain,
                "Referer": f"{origin_domain}/contact-us",
                "User-Agent": "Mozilla/5.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=12, context=ssl.create_default_context()) as resp:
            _ = resp.read()
    except Exception as exc:
        print(f"[relay-warn] FormSubmit relay non-fatal notice: {exc}", file=sys.stderr)


class ReusableTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


class YixingPortalHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIST_DIR), **kwargs)

    def send_json(self, code: int, obj: dict) -> None:
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        req_path = parsed.path

        if req_path == "/api/health":
            return self.send_json(200, {
                "status": "ok",
                "brand": BRAND_NAME,
                "domain": TARGET_DOMAIN,
                "routed_email": TARGET_EMAIL,
            })

        clean = req_path.rstrip("/")
        if not clean:
            self.path = "/index.html"
        else:
            rel = clean.lstrip("/")
            target_dir = DIST_DIR / rel
            if target_dir.is_dir() and (target_dir / "index.html").exists():
                self.path = f"/{rel}/index.html"
            elif (DIST_DIR / f"{rel}.html").exists():
                self.path = f"/{rel}.html"
            else:
                self.path = req_path
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path not in ("/api/inquiry", "/api/rfq", "/api/contact"):
            return self.send_json(404, {"status": "error", "error": "Endpoint not found"})

        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0 or length > 65536:
            return self.send_json(400, {"status": "error", "error": "Invalid request body size"})

        raw_body = self.rfile.read(length).decode("utf-8", errors="replace")
        ctype = (self.headers.get("Content-Type") or "").lower()
        if "application/json" in ctype:
            try:
                payload = json.loads(raw_body)
            except json.JSONDecodeError:
                return self.send_json(400, {"status": "error", "error": "Malformed JSON payload"})
        else:
            parsed_qs = urllib.parse.parse_qs(raw_body, keep_blank_values=True)
            payload = {k: v[0] if v else "" for k, v in parsed_qs.items()}

        if not isinstance(payload, dict):
            return self.send_json(400, {"status": "error", "error": "Invalid payload object"})

        # Honeypot protection
        if str(payload.get("website_url", "")).strip() or str(payload.get("website_trap", "")).strip():
            return self.send_json(400, {"status": "rejected", "error": "Invalid submission"})

        name = str(payload.get("name", "")).strip()
        email = str(payload.get("email", "")).strip()
        if not name or "@" not in email or "." not in email.split("@")[-1]:
            return self.send_json(400, {"status": "error", "error": "Valid name and email are required"})

        record = {
            "received_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "routed_to": TARGET_EMAIL,
            "name": name,
            "email": email,
            "sku": str(payload.get("sku") or payload.get("details") or "").strip(),
            "qty": str(payload.get("qty") or "").strip(),
            "message": str(payload.get("requirements") or payload.get("message") or "").strip(),
            "page_url": str(payload.get("page_url") or "").strip(),
            "remote_ip": self.headers.get("X-Real-IP") or self.client_address[0],
        }
        with open(INQUIRY_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

        threading.Thread(target=relay_formsubmit, args=(payload,), daemon=True).start()

        return self.send_json(200, {
            "status": "success",
            "routed_to": TARGET_EMAIL,
            "message": f"Thank you. Your inquiry has been routed to {TARGET_EMAIL}.",
        })


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("API_PORT", "8114"))
    host = os.environ.get("API_HOST", "127.0.0.1")
    with ReusableTCPServer((host, port), YixingPortalHandler) as httpd:
        print(f"YIXING BAGS API server listening on http://{host}:{port} -> routed_to={TARGET_EMAIL}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
