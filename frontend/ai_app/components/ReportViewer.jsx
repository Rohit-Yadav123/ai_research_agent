import ReactMarkdown from "react-markdown";

export default function ReportViewer({
  report,
}) {
  return (
    <div className="card">
      <h2>Research Report</h2>

      <ReactMarkdown>
        {report}
      </ReactMarkdown>
    </div>
  );
}