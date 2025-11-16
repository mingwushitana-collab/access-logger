from flask import Flask, request
from user_agents import parse
import csv
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "access_log.csv")

def write_log(data):
    file_exists = os.path.isfile(LOG_PATH)
    with open(LOG_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow([
                "timestamp", "ip", "device", "os", "browser", "user_agent"
            ])
        writer.writerow(data)

@app.route("/")
def index():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)

    ua_string = request.headers.get("User-Agent", "")
    ua = parse(ua_string)

    if ua.is_mobile:
        device = "Mobile"
    elif ua.is_tablet:
        device = "Tablet"
    else:
        device = "PC"

    log = [
        datetime.utcnow().isoformat(),
        ip,
        device,
        ua.os.family,
        ua.browser.family,
        ua_string
    ]

    write_log(log)
    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
