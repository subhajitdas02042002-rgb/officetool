import ipaddress
import os
import platform
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

from flask import Flask, jsonify, request, send_file

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))
WIN = platform.system() == "Windows"


def ping(ip):
    """Send one real ICMP ping with the system ping command."""
    if WIN:
        cmd = ["ping", "-n", "1", "-w", "2000", ip]
        flags = 0x08000000  # no console window
    else:
        cmd = ["ping", "-c", "1", "-W", "2", ip]
        flags = 0
    try:
        out = subprocess.run(cmd, capture_output=True, text=True,
                             timeout=6, creationflags=flags).stdout
    except Exception:
        return {"up": False, "ms": None}
    up = "ttl=" in out.lower()
    m = re.search(r"time[=<]\s*([\d.]+)", out, re.I)
    return {"up": up, "ms": round(float(m.group(1))) if up and m else None}


@app.get("/")
def index():
    return send_file(os.path.join(BASE, "index.html"))


@app.post("/api/ping")
def api_ping():
    ips = (request.get_json(silent=True) or {}).get("ips", [])
    valid = []
    for ip in ips[:50]:
        try:
            if isinstance(ipaddress.ip_address(str(ip)), ipaddress.IPv4Address):
                valid.append(str(ip))
        except ValueError:
            pass
    with ThreadPoolExecutor(max_workers=10) as ex:
        return jsonify(dict(zip(valid, ex.map(ping, valid))))


if __name__ == "__main__":
    try:
        from waitress import serve
        serve(app, host="0.0.0.0", port=5000)
    except ImportError:
        app.run(host="0.0.0.0", port=5000)
