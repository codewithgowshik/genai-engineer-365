import re

def select_tool(user_request: str):
    request = user_request.strip()
    lowered = request.lower()

    if any(x in lowered for x in ("search", "find online", "look up", "research")):
        query = re.sub(r"^(please\\s+)?(search|find online|look up|research)(\\s+for)?\\s*", "", request, flags=re.I).strip()
        if not query:
            raise ValueError("Please provide a search query.")
        return "web_search", query

    match = re.search(r"\\b(?:get|fetch|retrieve)\\s+(?:post\\s*)?(\\d+)\\b", lowered)
    if match:
        return "api_tool", int(match.group(1))

    if any(x in lowered for x in ("calculate", "what is", "multiply", "add", "subtract", "divide")):
        expression = re.sub(r"^\\s*calculate\\s+", "", request, flags=re.I)
        expression = expression.replace("×", "*").replace("÷", "/")
        expression = re.sub(r"\\b(multiplied by|times)\\b", "*", expression, flags=re.I)
        expression = re.sub(r"\\bdivided by\\b", "/", expression, flags=re.I)
        expression = re.sub(r"\\bplus\\b", "+", expression, flags=re.I)
        expression = re.sub(r"\\bminus\\b", "-", expression, flags=re.I)
        expression = re.sub(r"[^0-9+\\-*/().% ]", "", expression).strip()
        if not expression:
            raise ValueError("Enter an expression, e.g. 25 * 40.")
        return "calculator", expression

    raise ValueError("Try 'calculate 25 * 40', 'search Python frameworks', or 'get post 10'.")
