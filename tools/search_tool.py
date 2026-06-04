from duckduckgo_search import DDGS

def search_web(query):
    urls = []

    with DDGS() as ddgs:

        results = ddgs.text(
            query,
            max_results=5
        )

        for result in results:
            if "href" in result:
                urls.append(result['href'])


    return urls