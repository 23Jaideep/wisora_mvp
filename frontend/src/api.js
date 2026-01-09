import axios from "axios";

const BASE_URL = "http://localhost:8000";

export const submitCheckin = async (checkin) => {
  const response = await axios.post(`${BASE_URL}/checkin`, checkin);
  return response.data;
};

export const getWeeklySummary = async (start_date, end_date) => {
  const response = await axios.get(`${BASE_URL}/weekly-summary`, {
    params: { start_date, end_date },
  });
  return response.data;
};
