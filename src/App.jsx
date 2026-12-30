import { useEffect, useState } from "react";
import { Activity, Brain, IndianRupee, ShieldCheck } from "lucide-react";
import { fetchAnalysis, trainModel } from "./api";
import AnalysisPanel from "./components/AnalysisPanel";
import ModelMetrics from "./components/ModelMetrics";
import PredictionForm from "./components/PredictionForm";

export default function App() {
  const [analysis, setAnalysis] = useState(null);
  const [metrics, setMetrics] = useState(null);
  const [error, setError] = useState("");
  const [loadingAnalysis, setLoadingAnalysis] = useState(false);
  const [training, setTraining] = useState(false);

  async function loadAnalysis() {
    setLoadingAnalysis(true);
    setError("");
    try {
      const data = await fetchAnalysis();
      setAnalysis(data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message);
    } finally {
      setLoadingAnalysis(false);
    }
  }

  async function handleTrain() {
    setTraining(true);
    setError("");
    try {
      const result = await trainModel();
      setMetrics(result);
    } catch (err) {
      setError(err.response?.data?.detail || err.message);
    } finally {
      setTraining(false);
    }
  }

  useEffect(() => {
    loadAnalysis();
  }, []);

  return (
    <main className="page">
      <section className="hero">
        <div>
          <p className="eyebrow">MediBuddy Insurance Analytics</p>
          <h1>Healthcare Policy Claim Analysis and Prediction</h1>
          <p className="subtitle">
            Analyze claim drivers like age, BMI, smoking status, gender, dependents,
            and region. Train a tuned machine learning model to predict policy claim amount.
          </p>
          <div className="heroActions">
            <button onClick={loadAnalysis} disabled={loadingAnalysis}>
              <Activity size={18} />
              {loadingAnalysis ? "Loading..." : "Refresh Analysis"}
            </button>
            <button className="secondary" onClick={handleTrain} disabled={training}>
              <Brain size={18} />
              {training ? "Training..." : "Train Best Model"}
            </button>
          </div>
          {error && <div className="error">{error}</div>}
        </div>

        <div className="statGrid">
          <div className="statCard">
            <IndianRupee />
            <span>Average Spend</span>
            <strong>
              {analysis ? ₹${analysis.averagepolicyspend.toLocaleString()} : "-"}
            </strong>
          </div>
          <div className="statCard">
            <ShieldCheck />
            <span>Model Status</span>
            <strong>{metrics ? "Trained" : "Not trained"}</strong>
          </div>
        </div>
      </section>

      {metrics && <ModelMetrics metrics={metrics} />}

      <PredictionForm modelReady={Boolean(metrics)} />

      {analysis && <AnalysisPanel analysis={analysis} />}
    </main>
  );
}