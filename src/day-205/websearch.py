
from ddgs import DDGS


# ==================================
# 1. Web Search Tool
# ==================================

def web_search(query):

    # Validate input
    if not query or not query.strip():
        return "Error: Search query cannot be empty."

    try:

        print(f"\nSearching the web for: {query}")

        # Perform web search
        results = DDGS().text(
            query,
            region="uk-en",
            max_results=5
        )

        # Check search results
        if not results:
            return "No search results found."

        search_results = []

        # Extract useful information
        for index, result in enumerate(results, start=1):

            title = result.get("title", "No title")
            url = result.get("href", "No URL")
            description = result.get("body", "No description")

            formatted_result = {
                "number": index,
                "title": title,
                "url": url,
                "description": description
            }

            search_results.append(formatted_result)

        return search_results

    except Exception as error:

        return f"Search failed: {error}"


# ==================================
# 2. Test Web Search Tool
# ==================================

if __name__ == "__main__":

    results = web_search("Python programming tutorials")

    if isinstance(results, list):

        for item in results:

            print(f"\n{item['number']}. {item['title']}")
            print(f"URL: {item['url']}")
            print(f"Description: {item['description']}")

    else:

        print(results)
