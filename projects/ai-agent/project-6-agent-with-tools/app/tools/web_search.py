from ddgs import DDGS

def search_web(query, max_results=5):
    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")
    results = DDGS().text(query.strip(), region="uk-en", max_results=max_results)
    return [
        {
            "title": item.get("title", "Untitled"),
            "url": item.get("href", ""),
            "description": item.get("body", ""),
        }
        for item in results
    ]
