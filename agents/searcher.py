from tools.search_tool import search_web

def searcher_node(state):

    query = state["query"]

    urls = search_web(query)

    return {
        "urls": urls
    }