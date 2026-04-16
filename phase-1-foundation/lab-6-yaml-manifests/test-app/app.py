from flask import Flask
import mysql.connector
import os
import socket
from datetime import datetime

app = Flask(__name__)

DB_HOST = os.environ.get("DATABASE_HOST", "mysql-training")
DB_PORT = int(os.environ.get("DATABASE_PORT", "3306"))
DB_USER = os.environ.get("DATABASE_USER", "root")
DB_PASS = os.environ.get("DATABASE_PASSWORD", "trainingpass")
DB_NAME = os.environ.get("DATABASE_NAME", "appdb")


def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME,
    )


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS visits (
            id INT AUTO_INCREMENT PRIMARY KEY,
            pod_name VARCHAR(255),
            visited_at DATETIME
        )
        """
    )
    conn.commit()
    cursor.close()
    conn.close()


@app.route("/")
def index():
    pod_name = socket.gethostname()

    # Record this visit
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO visits (pod_name, visited_at) VALUES (%s, %s)",
        (pod_name, datetime.utcnow()),
    )
    conn.commit()

    # Fetch all visits
    cursor.execute("SELECT id, pod_name, visited_at FROM visits ORDER BY id DESC LIMIT 20")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    # Build a simple HTML page
    rows_html = ""
    for row in rows:
        rows_html += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr>\n"

    return f"""<!DOCTYPE html>
<html>
<head><title>K8s Lab - Visit Tracker</title>
<style>
  body {{ font-family: monospace; background: #0f172a; color: #e2e8f0; padding: 2rem; }}
  h1 {{ color: #38bdf8; }}
  table {{ border-collapse: collapse; margin-top: 1rem; }}
  th, td {{ border: 1px solid #334155; padding: 0.5rem 1rem; text-align: left; }}
  th {{ background: #1e293b; color: #94a3b8; }}
  .info {{ color: #4ade80; }}
</style>
</head>
<body>
  <h1>Visit Tracker</h1>
  <p class="info">Served by pod: <strong>{pod_name}</strong></p>
  <p class="info">Database: {DB_HOST}:{DB_PORT}/{DB_NAME}</p>
  <h2>Recent Visits</h2>
  <table>
    <tr><th>ID</th><th>Pod</th><th>Time</th></tr>
    {rows_html}
  </table>
  <p>Refresh the page to add a new visit. Each row is persisted in MySQL on the PersistentVolume.</p>
</body>
</html>"""


@app.route("/healthz")
def health():
    return "ok", 200


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
