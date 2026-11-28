#!/usr/bin/env python3
"""
IndexNow Broadcast Script for YIXING BAGS (pufferbagsoem.com).
Submits all sitemap URLs to IndexNow, Bing, and Yandex.
"""
import json
import os
import ssl
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
DIST_DIR = ROOT / "site" / "dist"
DOCS_SEO_DIR = ROOT / "docs" / "seo"
DOCS_SEO_DIR.mkdir(parents=True, exist_ok=True)

cfg_path = ROOT / "yixing_site_config.json"
if not cfg_path.exists():
    cfg_path = ROOT / "templates" / "site_config.json"
CONFIG = json.loads(cfg_path.read_text(encoding="utf-8"))

DOMAIN = CONFIG["domain"]
HOST = f"www.{DOMAIN}"
KEY = CONFIG["indexnow_key"]
KEY_LOC = f"https://{HOST}/{KEY}.txt"


def main():
    urls = []
    seen = set()
    ns = {"ns": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for sm in ("sitemap.xml", "sitemap-dpp.xml"):
        sm_path = DIST_DIR / sm
        if sm_path.exists():
            tree = ET.parse(sm_path)
            for loc in tree.getroot().findall(".//ns:loc", ns):
                u = (loc.text or "").strip()
                if u and u not in seen:
                    seen.add(u)
                    urls.append(u)

    if not urls:
        print("❌ No URLs found in sitemaps.")
        sys.exit(1)

    # Verify live key file
    key_ok = False
    try:
        key_req = urllib.request.Request(KEY_LOC, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(key_req, timeout=15, context=ssl.create_default_context()) as r:
            body = r.read().decode("utf-8", errors="ignore").strip()
            key_ok = (r.status == 200 and body == KEY)
    except Exception as exc:
        print(f"[warn] Key check error for {KEY_LOC}: {exc}")

    print(f"Key file verify: ok={key_ok}, url={KEY_LOC}")

    payload = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOC,
        "urlList": urls,
    }).encode("utf-8")

    results = {}
    for endpoint in (
        "https://api.indexnow.org/indexnow",
        "https://www.bing.com/indexnow",
        "https://yandex.com/indexnow",
    ):
        try:
            req = urllib.request.Request(
                endpoint,
                data=payload,
                headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "Mozilla/5.0"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=20, context=ssl.create_default_context()) as resp:
                results[endpoint] = {"status": resp.status, "ok": True}
                print(f"✅ [{resp.status}] IndexNow pushed {len(urls)} URLs -> {endpoint}")
        except urllib.error.HTTPError as exc:
            results[endpoint] = {"status": exc.code, "ok": False, "reason": str(exc.reason)}
            print(f"⚠️ [{exc.code}] {endpoint}: {exc.reason}")
        except Exception as exc:
            results[endpoint] = {"status": None, "ok": False, "reason": str(exc)}
            print(f"⚠️ [ERR] {endpoint}: {exc}")

    report = {
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "host": HOST,
        "key_verified": key_ok,
        "key_url": KEY_LOC,
        "total_urls_submitted": len(urls),
        "results": results,
    }
    out_path = DOCS_SEO_DIR / "indexnow-live-report.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"📄 Saved {out_path}")


if __name__ == "__main__":
    main()
