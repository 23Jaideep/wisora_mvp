import { useState } from "react";
import { getWeeklySummary } from "../api";
export default function WeeklySummary() {
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [summary, setSummary] = useState(null);

  const handleFetch = async () => {
    const data = await getWeeklySummary(startDate, endDate);
    setSummary(data);
  };
  return (
    <div>
      <h2>Weekly Summary</h2>
      <input type="date" value={startDate} onChange={e => setStartDate(e.target.value)} />
      <input type="date" value={endDate} onChange={e => setEndDate(e.target.value)} />
      <button onClick={handleFetch}>Get Summary</button>

      {summary && (
        <div>
          <p>{summary.insight_text}</p>
          <h4>Time Distribution:</h4>
          <ul>
            {Object.entries(summary.time_distribution).map(([fa, hrs]) => (
              <li key={fa}>{fa}: {hrs} hrs</li>
            ))}
          </ul>
          <p>Average Fatigue: {summary.avg_fatigue}</p>
          <p>Fatigue Trend: {summary.fatigue_trend}</p>
          <p>Sleep Warning: {summary.sleep_warning ? "Yes" : "No"}</p>
        </div>
      )}
    </div>
  );
}
