import { useState } from "react";

import api from "../services/api";

import SearchBox from "../components/SearchBox";

import ResearchProgress from "../components/ResearchProgress";

import SourcesPanel from "../components/SourcesPanel";

import ReportViewer from "../components/ReportViewer";

export default function Home() {

  const [query, setQuery] =
    useState("");

  const [loading, setLoading] =
    useState(false);

  const [report, setReport] =
    useState("");

  const [sources, setSources] =
    useState([]);

  const [steps, setSteps] =
    useState([]);

  const startResearch =
    async () => {

      setLoading(true);

      setSteps([
        "Planning..."
      ]);

      const response =
        await api.post(
          "/research",
          {
            query,
          }
        );

      setSteps([
        "Planning ✓",
        "Searching ✓",
        "Scraping ✓",
        "Analyzing ✓",
        "Writing Report ✓",
      ]);

      setReport(
        response.data.report
      );

      setSources(
        response.data.sources || []
      );

      setLoading(false);
    };

  return (
  <div className="container">

    <h1>AI Research Assistant</h1>

    <SearchBox
      query={query}
      setQuery={setQuery}
      onSearch={startResearch}
      loading={loading}
    />

    {steps.length > 0 && (
      <ResearchProgress steps={steps} />
    )}

    {sources.length > 0 && (
      <SourcesPanel sources={sources} />
    )}

    {report && (
      <ReportViewer report={report} />
    )}

  </div>
);
}