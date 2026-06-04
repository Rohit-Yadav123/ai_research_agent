from tools.scraper_tool import scrape_url

def scraper_node(state):
    urls = state['urls']

    documents = []

    for url in urls:
        content = scrape_url(url)

        documents.append(content)

    return {
        "documents": "\n".join(documents)
    }