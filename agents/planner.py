from config import llm

def planner_node(state):

    query = state["query"]

    prompt = f"""
    Create a research plan.

    Topic:
    {query}

    Generate 5 research areas.
    """

    response = llm.invoke(prompt)

    return {
        "plan": response.content
    }