export default function SearchBox({
  query,
  setQuery,
  onSearch,
  loading,
}) {
  return (
    <div className="search-container">
      <textarea
        placeholder="Enter research topic..."
        value={query}
        onChange={(e) =>
          setQuery(e.target.value)
        }
      />

      <button
        onClick={onSearch}
        disabled={loading}
      >
        {loading
          ? "Researching..."
          : "Start Research"}
      </button>
    </div>
  );
}