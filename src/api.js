import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  timeout: 120000
});

export async function fetchAnalysis() {
  const response = await api.get("/analysis");
  return response.data;
}

export async function trainModel() {
  const response = await api.post("/train");
  return response.data;
}

export async function predictClaim(payload) {
  const response = await api.post("/predict", payload);
  return response.data;
}