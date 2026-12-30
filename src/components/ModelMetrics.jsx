export default function ModelMetrics({ metrics }) {
  return (
    <section className="card">
      <h2>Best Model Performance</h2>
      <div className="metricGrid">
        <div>
          <span>Best Model</span>
          <strong>{metrics.bestmodel}</strong>
        </div>
        <div>
          <span>MAE</span>
          <strong>{metrics.mae}</strong>
        </div>
        <div>
          <span>RMSE</span>
          <strong>{metrics.rmse}</strong>
        </div>
        <div>
          <span>R2 Score</span>
          <strong>{metrics.r2score}</strong>
        </div>
      </div>

      <h3>Best Hyperparameters</h3>
      <pre>{JSON.stringify(metrics.bestparams, null, 2)}</pre>
    </section>
  );
}