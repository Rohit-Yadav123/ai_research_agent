from config import llm

def writer_node(state):
    query = state['query']
    analysis = state['analysis']

    prompt = f"""

    Topic:
    {query}

    Findings:
    {analysis}

    Write a detailed research report.

    Include:

    - Introduction
    - Findings
    - Insights
    - Conclusion

    """

    response = llm.invoke(prompt)

    return {
        "report": response.content
    }