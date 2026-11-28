#!/usr/bin/env python3
"""
Env-Driven Production Deployment Pipeline for YIXING BAGS (pufferbagsoem.com).
Reads DEPLOY_HOST, DEPLOY_PORT, DEPLOY_USER, DEPLOY_PASS, DEPLOY_PATH, API_PORT from env.
Never hardcodes SSH credentials or IP addresses.
"""
import json
import os
import subprocess
import sys
import tarfile
from pathlib import Path

import paramiko

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
DIST_DIR = ROOT / "site" / "dist"
DATA_DIR = ROOT / "site" / "data"
SCRIPTS_DIR = ROOT / "scripts"

CFG_PATH = ROOT / "yixing_site_config.json"
if not CFG_PATH.exists():
    CFG_PATH = ROOT / "templates" / "site_config.json"
CONFIG = json.loads(CFG_PATH.read_text(encoding="utf-8"))
DOMAIN = CONFIG["domain"]

HOST = os.environ["DEPLOY_HOST"]
PORT = int(os.environ.get("DEPLOY_PORT", "2222"))
USER = os.environ.get("DEPLOY_USER", "ubuntu")
PASS = os.environ["DEPLOY_PASS"]
REMOTE_DIR = os.environ.get("DEPLOY_PATH", f"/var/www/{DOMAIN}")
API_PORT = int(os.environ.get("API_PORT", "8114"))
TAR_LOCAL = Path(f"/tmp/{DOMAIN}_deploy.tar.gz")

NGINX_CONF = f"""# Nginx Clean URLs & SSL Configuration for {DOMAIN}
server {{
    listen 80;
    listen [::]:80;
    server_name {DOMAIN} www.{DOMAIN};
    root {REMOTE_DIR};
    index index.html;

    if ($host = {DOMAIN}) {{
        return 301 https://www.{DOMAIN}$request_uri;
    }}

    if ($request_uri ~ ^/(?!(google|yandex_|naver|baidu|BingSiteAuth))(.+)\\.html(\\?.*)?$) {{
        return 301 /$2$3;
    }}

    location /api/ {{
        proxy_pass http://127.0.0.1:{API_PORT};
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }}

    location / {{
        try_files $uri $uri/ $uri/index.html $uri.html =404;
    }}

    location ~* \\.xml$ {{
        default_type text/xml;
        charset utf-8;
        add_header Cache-Control "public, max-age=3600";
        try_files $uri =404;
    }}

    location ~* ^/(robots|llms|llms-full)\\.txt$ {{
        default_type text/plain;
        charset utf-8;
        add_header Cache-Control "public, max-age=3600";
        add_header Access-Control-Allow-Origin "*";
        try_files $uri =404;
    }}

    location ~* \\.(css|js|jpg|jpeg|png|gif|ico|svg|webp|woff|woff2|ttf|eot)$ {{
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }}

    gzip on;
    gzip_vary on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml image/svg+xml;
}}

server {{
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name {DOMAIN} www.{DOMAIN};
    root {REMOTE_DIR};
    index index.html;

    ssl_certificate /etc/ssl/certs/{DOMAIN}.crt;
    ssl_certificate_key /etc/ssl/private/{DOMAIN}.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    if ($host = {DOMAIN}) {{
        return 301 https://www.{DOMAIN}$request_uri;
    }}

    if ($request_uri ~ ^/(?!(google|yandex_|naver|baidu|BingSiteAuth))(.+)\\.html(\\?.*)?$) {{
        return 301 /$2$3;
    }}

    location /api/ {{
        proxy_pass http://127.0.0.1:{API_PORT};
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }}

    location / {{
        try_files $uri $uri/ $uri/index.html $uri.html =404;
    }}

    location ~* \\.xml$ {{
        default_type text/xml;
        charset utf-8;
        add_header Cache-Control "public, max-age=3600";
        try_files $uri =404;
    }}

    location ~* ^/(robots|llms|llms-full)\\.txt$ {{
        default_type text/plain;
        charset utf-8;
        add_header Cache-Control "public, max-age=3600";
        add_header Access-Control-Allow-Origin "*";
        try_files $uri =404;
    }}

    location ~* \\.(css|js|jpg|jpeg|png|gif|ico|svg|webp|woff|woff2|ttf|eot)$ {{
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }}

    gzip on;
    gzip_vary on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml image/svg+xml;

    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
}}
"""

SYSTEMD_UNIT = f"""[Unit]
Description=YIXING BAGS ({DOMAIN}) Isolated Inquiry API Service
After=network.target

[Service]
Type=simple
User={USER}
WorkingDirectory={REMOTE_DIR}
ExecStart=/usr/bin/python3 {REMOTE_DIR}/server.py {API_PORT}
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
"""


def run_security_gate():
    gate = SCRIPTS_DIR / "verify_security_and_benchmark.py"
    res = subprocess.run([sys.executable, str(gate)], cwd=str(ROOT))
    if res.returncode != 0:
        print("❌ Pre-flight security gate or benchmark failed. Deployment aborted!")
        sys.exit(1)


def build_tarball():
    if TAR_LOCAL.exists():
        TAR_LOCAL.unlink()

    def filter_appledouble(tarinfo):
        if Path(tarinfo.name).name.startswith("._"):
            return None
        return tarinfo

    with tarfile.open(TAR_LOCAL, "w:gz") as tar:
        for item in sorted(DIST_DIR.iterdir()):
            tar.add(item, arcname=item.name, filter=filter_appledouble)
        tar.add(DATA_DIR / "site_content.json", arcname="data/site_content.json")
        tar.add(SCRIPTS_DIR / "server.py", arcname="server.py")
    print(f"📦 Built deployment tarball {TAR_LOCAL} ({TAR_LOCAL.stat().st_size / 1024:.1f} KB)")


def run_sudo_script(ssh: paramiko.SSHClient, sftp: paramiko.SFTPClient, script_text: str) -> str:
    remote_sh = f"/tmp/deploy_{DOMAIN}.sh"
    with sftp.file(remote_sh, "w") as f:
        f.write(script_text)
    stdin, stdout, stderr = ssh.exec_command(f"sudo -S bash {remote_sh}", get_pty=False)
    stdin.write(PASS + "\n")
    stdin.flush()
    code = stdout.channel.recv_exit_status()
    out_s = stdout.read().decode("utf-8", errors="ignore")
    err_s = stderr.read().decode("utf-8", errors="ignore")
    ssh.exec_command(f"rm -f {remote_sh}")
    if code != 0:
        raise RuntimeError(f"Remote deployment failed ({code}):\nOUT: {out_s}\nERR: {err_s}")
    return out_s


def main():
    run_security_gate()
    build_tarball()

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(HOST, port=PORT, username=USER, password=PASS, timeout=25, banner_timeout=30)
    print(f"✅ SSH connected to {USER}@{HOST}:{PORT}")

    sftp = ssh.open_sftp()
    remote_tar = f"/tmp/{DOMAIN}_deploy.tar.gz"
    sftp.put(str(TAR_LOCAL), remote_tar)
    with sftp.file(f"/tmp/{DOMAIN}.nginx", "w") as f:
        f.write(NGINX_CONF)
    with sftp.file(f"/tmp/{DOMAIN}-api.service", "w") as f:
        f.write(SYSTEMD_UNIT)

    service_name = f"{DOMAIN.split('.')[0]}-api.service"
    remote_script = f"""set -euo pipefail
# Port collision check
if ss -tlpn | grep -q ":{API_PORT} " ; then
  if ! systemctl is-active --quiet {service_name}; then
    echo "ERROR: Port {API_PORT} is already occupied by another process!"
    ss -tlpn | grep ":{API_PORT} "
    exit 1
  fi
fi

mkdir -p {REMOTE_DIR}/data
# Preserve inquiries ledger & GSC verification HTML across deploys
if [ -f {REMOTE_DIR}/data/inquiries.jsonl ]; then
  cp {REMOTE_DIR}/data/inquiries.jsonl /tmp/{DOMAIN}_inquiries.bak
fi
rm -rf /tmp/{DOMAIN}_google_bak
mkdir -p /tmp/{DOMAIN}_google_bak
cp {REMOTE_DIR}/google*.html /tmp/{DOMAIN}_google_bak/ 2>/dev/null || true

find {REMOTE_DIR} -mindepth 1 -maxdepth 1 ! -name 'data' -exec rm -rf {{}} +
tar -xzf {remote_tar} -C {REMOTE_DIR}
find {REMOTE_DIR} -name '._*' -delete

if [ -f /tmp/{DOMAIN}_inquiries.bak ]; then
  mv /tmp/{DOMAIN}_inquiries.bak {REMOTE_DIR}/data/inquiries.jsonl
fi
cp /tmp/{DOMAIN}_google_bak/google*.html {REMOTE_DIR}/ 2>/dev/null || true
rm -rf /tmp/{DOMAIN}_google_bak {remote_tar}

chown -R {USER}:www-data {REMOTE_DIR}
chmod -R a+rX {REMOTE_DIR}

if [ ! -f /etc/ssl/certs/{DOMAIN}.crt ] || [ ! -f /etc/ssl/private/{DOMAIN}.key ]; then
  openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \\
    -keyout /etc/ssl/private/{DOMAIN}.key \\
    -out /etc/ssl/certs/{DOMAIN}.crt \\
    -subj "/CN=www.{DOMAIN}" \\
    -addext "subjectAltName=DNS:{DOMAIN},DNS:www.{DOMAIN}"
fi

mv /tmp/{DOMAIN}-api.service /etc/systemd/system/{service_name}
systemctl daemon-reload
systemctl enable {service_name}
systemctl restart {service_name}

mv /tmp/{DOMAIN}.nginx /etc/nginx/sites-available/{DOMAIN}
ln -sf /etc/nginx/sites-available/{DOMAIN} /etc/nginx/sites-enabled/{DOMAIN}
nginx -t
systemctl reload nginx
sleep 1
curl -sf http://127.0.0.1:{API_PORT}/api/health
echo ""
"""
    out = run_sudo_script(ssh, sftp, remote_script)
    print(out)
    sftp.close()
    ssh.close()
    TAR_LOCAL.unlink(missing_ok=True)
    print(f"🚀 Deployed {DOMAIN} to {HOST}:{PORT} ({REMOTE_DIR}) on API port {API_PORT}!")


if __name__ == "__main__":
    main()
