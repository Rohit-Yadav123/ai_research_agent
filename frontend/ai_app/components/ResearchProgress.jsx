export default function ResearchProgress({
  steps,
}) {
  return (
    <div className="card">
      <h2>Research Progress</h2>

      {steps.map((step, index) => (
        <div key={index}>
          {step}
        </div>
      ))}
    </div>
  );
}