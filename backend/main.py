# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import database, insights
from schemas import DailyCheckin  # import only from schemas

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Initialize DB
database.init_db()

@app.post("/checkin")
def add_checkin(checkin: DailyCheckin):
    try:
        database.add_daily_checkin(checkin.dict())  # pass dict, not model
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/weekly-summary")
def get_weekly_summary(start_date: str, end_date: str):
    entries = database.get_checkins(start_date, end_date)
    if not entries:
        raise HTTPException(status_code=404, detail="No check-ins found")
    summary = insights.compute_weekly_summary(entries)
    return summary
