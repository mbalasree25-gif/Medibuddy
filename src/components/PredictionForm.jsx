import { useState } from "react";
import { predictClaim } from "../api";

const initialForm = {
  age: 35,
  sex: "male",
  bmi: 26.5,
  children: 1,
  smoker: "no",
  region: "southeast"
};

export default function PredictionForm({ modelReady }) {
  const [form, setForm] = useState(initialForm);
  const [prediction, setPrediction] = useState(null);
  const [error, setError] = useState("");

  function updateField(event) {
    const { name, value } = event.target;
    setForm((current) => ({
      ...current,
      [name]: ["age", "children"].includes(name)
        ? Number.parseInt(value || "0", 10)
        : name === "bmi"
          ? Number.parseFloat(value || "0")
          : value
    }));
  }

  async function submit(event) {
    event.preventDefault();
    setError("");
    setPrediction(null);

    try {
      const result = await predictClaim(form);
      setPrediction(result.predictedclaimamount);
    } catch (err) {
      setError(err.response?.data?.detail || err.message);
    }
  }

  return (
    <section className="card">
      <h2>Predict Claim Amount</h2>
      {!modelReady && (
        <p className="hint">
          Train the model first. If a trained model file already exists, prediction will still work.
        </p>
      )}

      <form className="formGrid" onSubmit={submit}>
        <label>
          Age
          <input name="age" type="number" value={form.age} onChange={updateField} min="0" max="120" />
        </label>

        <label>
          Gender
          <select name="sex" value={form.sex} onChange={updateField}>
            <option value="male">Male</option>
            <option value="female">Female</option>
          </select>
        </label>

        <label>
          BMI
          <input name="bmi" type="number" value={form.bmi} onChange={updateField} step="0.1" min="1" />
        </label>

        <label>
          Dependents
          <input name="children" type="number" value={form.children} onChange={updateField} min="0" max="20" />
        </label>

        <label>
          Smoker
          <select name="smoker" value={form.smoker} onChange={updateField}>
            <option value="no">No</option>
            <option value="yes">Yes</option>
          </select>
        </label>

        <label>
          Region
          <select name="region" value={form.region} onChange={updateField}>
            <option value="northeast">Northeast</option>
            <option value="northwest">Northwest</option>
            <option value="southeast">Southeast</option>
            <option value="southwest">Southwest</option>
          </select>
        </label>

        <button type="submit">Predict</button>
      </form>

      {prediction !== null && (
        <div className="prediction">
          Predicted claim amount: <strong>₹{prediction.toLocaleString()}</strong>
        </div>
      )}

      {error && <div className="error">{error}</div>}
    </section>
  );
}