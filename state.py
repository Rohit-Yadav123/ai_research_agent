from typing import TypedDict, List

class AgentState(TypedDict):

    query: str

    plan: str

    urls: List[str]

    documents: str

    analysis: str

    report: str