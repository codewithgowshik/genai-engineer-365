from calculator import safe_calculator
from websearch import web_search
from api_tool import get_post


# -----------------------------
# TOOL 1: Multiplication
# -----------------------------

def calculator(a, b):
    return a * b


# -----------------------------
# TOOL 2: Square
# -----------------------------

def square(number):
    return number * number


# -----------------------------
# TOOL 3: Safe Calculator
# -----------------------------

def calculate(expression):
    return safe_calculator(expression)


# -----------------------------
# TOOL 4: Web Search
# -----------------------------

def search_web(query):
    return web_search(query)


# -----------------------------
# TOOL 5: External API
# -----------------------------

def fetch_post(post_id):
    return get_post(post_id)


# -----------------------------
# REASON: Select the correct tool
# -----------------------------

def reason(task):

    task = task.lower()

    if "search" in task or "find online" in task:
        return "web_search"

    elif "post" in task:
        return "external_api"

    elif "calculate" in task:
        return "safe_calculator"

    elif "square" in task:
        return "square"

    elif "multiply" in task:
        return "multiplication"

    else:
        return None


# -----------------------------
# ACT: Execute the selected tool
# -----------------------------

def act(
    tool,
    a=None,
    b=None,
    expression=None,
    query=None,
    post_id=None
):

    if tool == "multiplication":
        return calculator(a, b)

    elif tool == "square":
        return square(a)

    elif tool == "safe_calculator":
        return calculate(expression)

    elif tool == "web_search":
        return search_web(query)

    elif tool == "external_api":
        return fetch_post(post_id)

    else:
        return {
            "success": False,
            "error": "Unknown tool."
        }


# -----------------------------
# OBSERVE: Inspect tool output
# -----------------------------

def observe(result):

    print("\n[OBSERVATION]")

    if isinstance(result, dict):

        if result.get("success") is True:
            print("Tool execution successful.")

            for key, value in result.items():
                if key != "success":
                    print(f"{key}: {value}")

        else:
            print("Tool execution failed.")
            print("Error:", result.get("error"))

    elif isinstance(result, list):

        if result:
            print(f"Found {len(result)} search results.")

            for item in result:
                print("\nTitle:", item.get("title"))
                print("URL:", item.get("url"))
                print("Description:", item.get("description"))

        else:
            print("No search results found.")

    elif isinstance(result, (int, float)):
        print("Result:", result)

    elif isinstance(result, str):
        print(result)

    else:
        print("No valid result received.")


# -----------------------------
# FEEDBACK: Evaluate the result
# -----------------------------

def feedback(result):

    if isinstance(result, dict):
        return result.get("success") is True

    if isinstance(result, list):
        return len(result) > 0

    if isinstance(result, (int, float)):
        return True

    return False


# -----------------------------
# AGENT: Complete workflow
# -----------------------------

def agent(
    task,
    a=None,
    b=None,
    expression=None,
    query=None,
    post_id=None
):

    print("\n========== AI AGENT ==========")

    print("\n[GOAL]")
    print("Task:", task)

    # Step 1: Reason
    print("\n[REASON]")

    tool = reason(task)

    if tool is None:
        print("No suitable tool found.")
        print("[STOP] Agent stopped.")
        return None

    print("Selected tool:", tool)

    # Step 2: Act
    print("\n[ACTION]")
    print("Executing:", tool)

    result = act(
        tool,
        a=a,
        b=b,
        expression=expression,
        query=query,
        post_id=post_id
    )

    # Step 3: Observe
    observe(result)

    # Step 4: Feedback
    print("\n[FEEDBACK]")

    if feedback(result):
        print("Tool execution successful.")
    else:
        print("Tool execution failed.")

    # Step 5: Stop
    print("\n[STOP]")
    print("Agent execution completed.")

    print("==============================\n")

    return result


# -----------------------------
# TEST THE AGENT
# -----------------------------

if __name__ == "__main__":

    # Test 1: Multiplication
    agent(
        task="multiply two numbers",
        a=10,
        b=5
    )

    # Test 2: Square
    agent(
        task="square a number",
        a=8
    )

    # Test 3: Safe Calculator
    agent(
        task="calculate an expression",
        expression="25 * 4 + 10"
    )

    # Test 4: Web Search
    agent(
        task="search for Python tutorials online",
        query="Python tutorials for beginners"
    )

    # Test 5: External API
    agent(
        task="get post information",
        post_id=1
    )
