from collections import defaultdict
import statistics

def compute_weekly_summary(entries):
    if not entries:
        return {}

    # Organize entries by date
    daily_data = defaultdict(lambda: {"study_hours": 0, "mood": 0, "fatigue": 0, "sleep_hours": 0, "focus_hours": defaultdict(float)})

    for e in entries:
        day = daily_data[e["date"]]
        day["study_hours"] += e["study_hours"]
        day["mood"] = e["mood"]
        day["fatigue"] = e["fatigue"]
        day["sleep_hours"] = e["sleep_hours"]
        day["focus_hours"][e["focus_area"]] += e["study_hours"]

    # Consistency
    active_days = sum(1 for d in daily_data.values() if d["study_hours"] >= 1)
    consistency = active_days / 7

    # Avg fatigue & sleep
    avg_fatigue = statistics.mean(d["fatigue"] for d in daily_data.values())
    avg_sleep = statistics.mean(d["sleep_hours"] for d in daily_data.values())
    sleep_warning = avg_sleep < 7

    # Fatigue trend
    sorted_dates = sorted(daily_data.keys())
    fatigue_trend = daily_data[sorted_dates[-1]]["fatigue"] - daily_data[sorted_dates[0]]["fatigue"]

    # Time distribution
    time_distribution = defaultdict(float)
    for d in daily_data.values():
        for fa, hrs in d["focus_hours"].items():
            time_distribution[fa] += hrs

    # Insight text
    insight_parts = []
    if consistency >= 0.85:
        insight_parts.append("Your consistency was good this week")
    elif consistency >= 0.6:
        insight_parts.append("Consistency was moderate")
    else:
        insight_parts.append("Consistency was low")

    if fatigue_trend > 0:
        insight_parts.append("Fatigue is increasing")
    elif fatigue_trend < 0:
        insight_parts.append("Fatigue is decreasing")
    else:
        insight_parts.append("Fatigue remained stable")

    if sleep_warning:
        insight_parts.append("Sleep was below recommended levels")

    if time_distribution:
        max_focus = max(time_distribution, key=time_distribution.get)
        total_hours = sum(time_distribution.values())
        if time_distribution[max_focus] / total_hours > 0.7:
            insight_parts.append(f"You spent most of your time on {max_focus}")
        else:
            insight_parts.append("Your study time was balanced across focus areas")

    insight_text = ", ".join(insight_parts) + "."

    return {
        "consistency": round(consistency, 2),
        "avg_fatigue": round(avg_fatigue, 1),
        "fatigue_trend": fatigue_trend,
        "sleep_warning": sleep_warning,
        "time_distribution": dict(time_distribution),
        "insight_text": insight_text
    }
