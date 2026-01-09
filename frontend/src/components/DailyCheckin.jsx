import { useState } from "react";
import { submitCheckin } from "../api";

const focusAreas = ["DSA", "DEV", "OTHER"];

export default function DailyCheckin() {
  const today = new Date().toISOString().split("T")[0];
  const [date, setDate] = useState(today);
  const [sleep, setSleep] = useState("");
  const [mood, setMood] = useState("");
  const [fatigue, setFatigue] = useState("");
  const [blocks, setBlocks] = useState(
    focusAreas.map(fa => ({ focus_area: fa, study_hours: "" }))
  );

  const handleSubmit = async () => {
    const checkin = {
      date,
      sleep_hours: parseFloat(sleep),
      mood: parseInt(mood),
      fatigue: parseInt(fatigue),
      study_blocks: blocks.map(b => ({
        focus_area: b.focus_area,
        study_hours: parseFloat(b.study_hours)
      }))
    };
    await submitCheckin(checkin);
    alert("Check-in submitted!");
  };

  return (
    <div>
      <h2>Daily Check-in</h2>
      <input type="date" value={date} onChange={e => setDate(e.target.value)} />
      <input
        type="number"
        placeholder="Sleep hours"
        value={sleep}
        onChange={e => setSleep(e.target.value)}
      />
      <input
        type="number"
        // min="1"
        // max="5"
        placeholder="Mood 1-5"
        value={mood}
        onChange={e => setMood(Number(e.target.value))}
      />
      <input
        type="number"
        placeholder="Fatigue 1-5"
        value={fatigue}
        // min="1"
        // max="5"
        onChange={e => setFatigue(Number(e.target.value))}
      />
      {blocks.map((b, i) => (
        <div key={i}>
          <input
            type="text"
            value={b.focus_area}
            onChange={e => {
              const newBlocks = [...blocks];
              newBlocks[i].focus_area = e.target.value;
              setBlocks(newBlocks);
            }}
          />
          <input
            type="number"
            value={b.study_hours}
            placeholder="Hours"
            onChange={e => {
              const newBlocks = [...blocks];
              newBlocks[i].study_hours = e.target.value;
              setBlocks(newBlocks);
            }}
          />
        </div>
      ))}
      <button
        type="button"
        onClick={() =>
          setBlocks([...blocks, { focus_area: "", study_hours: "" }])
        }
      >
        Add Subject
      </button>
      <button onClick={handleSubmit}>Submit</button>
    </div>
  );
}
