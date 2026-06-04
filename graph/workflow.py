from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state import AgentState

from agents.planner import planner_node
from agents.searcher import searcher_node
from agents.scraper import scraper_node
from agents.analyzer import analyzer_node
from agents.writer import writer_node

builder = StateGraph(
    AgentState
)

# =========================
# ADD NODES
# =========================

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "searcher",
    searcher_node
)

builder.add_node(
    "scraper",
    scraper_node
)

builder.add_node(
    "analyzer",
    analyzer_node
)

builder.add_node(
    "writer",
    writer_node
)

# =========================
# DEFINE FLOW
# =========================

builder.add_edge(
    START,
    "planner"
)

builder.add_edge(
    "planner",
    "searcher"
)

builder.add_edge(
    "searcher",
    "scraper"
)

builder.add_edge(
    "scraper",
    "analyzer"
)

builder.add_edge(
    "analyzer",
    "writer"
)

builder.add_edge(
    "writer",
    END
)

graph = builder.compile()
