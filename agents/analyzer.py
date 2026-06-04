from config import llm

def analyzer_node(state):
    docs = state['documents']

    prompt = f"""
    Analyze these documents.

    {docs}

    Extract:

    1. Key findings
    2. Trends
    3. Important Facts
    4. Challenges


    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }