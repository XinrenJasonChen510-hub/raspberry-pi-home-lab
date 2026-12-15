import logging
import sqlite3
import threading
import time
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).with_name("history.db")
INTERVAL_SECONDS = 60
KEEP_SECONDS = 7 * 24 * 3600


def init_db():
    with closing(sqlite3.connect(DB_PATH)) as db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS readings "
            "(ts INTEGER PRIMARY KEY, cpu REAL, temp REAL, mem REAL)"
        )
        db.commit()


def save_reading(status):
    now = int(time.time())
    memory = status["memory"]
    mem_percent = round(memory["used_mib"] / memory["total_mib"] * 100, 1)

    with closing(sqlite3.connect(DB_PATH)) as db:
        db.execute(
            "INSERT OR REPLACE INTO readings VALUES (?, ?, ?, ?)",
            (now, status["cpu"]["usage_percent"],
             status["cpu"]["temperature_c"], mem_percent),
        )
        db.execute("DELETE FROM readings WHERE ts < ?", (now - KEEP_SECONDS,))
        db.commit()


def get_history(hours=24):
    since = int(time.time()) - hours * 3600

    with closing(sqlite3.connect(DB_PATH)) as db:
        rows = db.execute(
            "SELECT ts, cpu, temp, mem FROM readings WHERE ts >= ? ORDER BY ts",
            (since,),
        ).fetchall()

    return [
        {"time": ts, "cpu": cpu, "temp": temp, "memory": mem}
        for ts, cpu, temp, mem in rows
    ]


def start_recording(get_status):
    def loop():
        while True:
            try:
                save_reading(get_status())
            except Exception:
                logging.exception("Failed to save reading")
            time.sleep(INTERVAL_SECONDS)

    threading.Thread(target=loop, daemon=True).start()
