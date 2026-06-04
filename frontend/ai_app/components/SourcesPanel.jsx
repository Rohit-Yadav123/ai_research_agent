export default function SourcesPanel({
  sources,
}) {
  return (
    <div className="card">
      <h2>Sources</h2>

      <ul>
        {sources.map(
          (source, index) => (
            <li key={index}>
              <a
                href={source}
                target="_blank"
                rel="noreferrer"
              >
                {source}
              </a>
            </li>
          )
        )}
      </ul>
    </div>
  );
}