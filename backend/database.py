# database.py
import sqlite3

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "wisora.db")


def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS daily_checkin (
        date TEXT,
        focus_area TEXT,
        study_hours REAL,
        mood INTEGER,
        fatigue INTEGER,
        sleep_hours REAL,
        PRIMARY KEY(date, focus_area)
    )
    ''')
    conn.commit()
    conn.close()

def add_daily_checkin(checkin_data: dict):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    for block in checkin_data["study_blocks"]:
        cursor.execute('''
        INSERT INTO daily_checkin (date, focus_area, study_hours, mood, fatigue, sleep_hours)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(date, focus_area) DO UPDATE SET
            study_hours=excluded.study_hours,
            mood=excluded.mood,
            fatigue=excluded.fatigue,
            sleep_hours=excluded.sleep_hours
        ''', (checkin_data["date"], block["focus_area"], block["study_hours"],
              checkin_data["mood"], checkin_data["fatigue"], checkin_data["sleep_hours"]))
    conn.commit()
    print("DB WRITE SUCCESSFUL")
    conn.close()


def get_checkins(start_date: str, end_date: str):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
    SELECT date, focus_area, study_hours, mood, fatigue, sleep_hours
    FROM daily_checkin
    WHERE date BETWEEN ? AND ?
    ''', (start_date, end_date))
    rows = cursor.fetchall()
    conn.close()
    entries = []
    for row in rows:
        entries.append({
            "date": row[0],
            "focus_area": row[1],
            "study_hours": row[2],
            "mood": row[3],
            "fatigue": row[4],
            "sleep_hours": row[5]
        })
    return entries
