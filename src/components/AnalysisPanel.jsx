function TableFromObject({ data }) {
  const rows = Object.entries(data || {});
  if (!rows.length) return <p>No data available.</p>;

  const columns = Object.keys(rows[0][1] || {});

  return (
    <div className="tableWrap">
      <table>
        <thead>
          <tr>
            <th>Group</th>
            {columns.map((column) => (
              <th key={column}>{column}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map(([group, values]) => (
            <tr key={group}>
              <td>{group}</td>
              {columns.map((column) => (
                <td key={column}>{values[column]}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function AnalysisBlock({ title, analysis }) {
  return (
    <article className="analysisBlock">
      <h3>{title}</h3>
      <p>{analysis.businessview}</p>
      {"correlationwithclaim" in analysis && (
        <p>
          <strong>Correlation with claim:</strong> {analysis.correlationwithclaim}
        </p>
      )}
      <TableFromObject data={analysis.summary} />
    </article>
  );
}

export default function AnalysisPanel({ analysis }) {
  return (
    <section className="card">
      <h2>Business Analysis</h2>

      <AnalysisBlock title="Gender Impact" analysis={analysis.genderanalysis} />
      <AnalysisBlock title="Geographic Location Impact" analysis={analysis.regionanalysis} />
      <AnalysisBlock title="Dependents Impact" analysis={analysis.dependentsanalysis} />
      <AnalysisBlock title="BMI Impact" analysis={analysis.bmianalysis} />
      <AnalysisBlock title="Smoking Status Impact" analysis={analysis.smokeranalysis} />
      <AnalysisBlock title="Age Impact" analysis={analysis.ageanalysis} />

      <h3>Recommendations</h3>
      <ul>
        {analysis.businessrecommendations.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </section>
  );
}