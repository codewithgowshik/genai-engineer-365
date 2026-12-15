from websearch import web_search


# ==================================
# 1. TOOL 1: Calculator
# ==================================

def calculator(a, b):
    return a * b


# ==================================
# 2. TOOL 2: Square
# ==================================

def square(a):
    return a * a


# ==================================
# 3. REASON: SELECT A TOOL
# ==================================

def reason(task):

    task = task.lower()

    if "multiply" in task:
        return "calculator"

    elif "square" in task:
        return "square"

    elif "search" in task or "find online" in task:
        return "web_search"

    else:
        return "unknown"


# ==================================
# 4. ACT: EXECUTE THE TOOL
# ==================================

def act(tool, a=None, b=None, query=None):

    if tool == "calculator":
        return calculator(a, b)

    elif tool == "square":
        return square(a)

    elif tool == "web_search":
        return web_search(query)

    else:
        return None


# ==================================
# 5. OBSERVE: RECEIVE TOOL OUTPUT
# ==================================

def observe(result):

    print("\n[OBSERVATION]")

    if isinstance(result, list):

        for item in result:

            print(f"\n{item['number']}. {item['title']}")
            print(f"URL: {item['url']}")
            print(f"Description: {item['description']}")

    else:

        print(result)

    return result


# ==================================
# 6. AGENT: CONTROL THE WORKFLOW
# ==================================

def agent(task, a=None, b=None, query=None):

    print("\n========== AGENT START ==========")

    print(f"[GOAL] {task}")

    # Reason
    selected_tool = reason(task)

    print(f"[REASON] Selected tool: {selected_tool}")

    # Stopping condition
    if selected_tool == "unknown":

        print("[STOP] No suitable tool found.")
        return

    # Action
    print(f"[ACTION] Executing {selected_tool}")

    result = act(
        selected_tool,
        a=a,
        b=b,
        query=query
    )

    # Observation
    observation = observe(result)

    # Feedback
    if observation is not None:
        print("\n[FEEDBACK] Tool returned a result.")

    else:
        print("\n[FEEDBACK] Tool execution failed.")

    print("[STOP] Agent finished.")

    print("========== AGENT END ==========\n")


# ==================================
# 7. TEST THE AGENT
# ==================================

if __name__ == "__main__":

    # Test 1: Calculator
    agent(
        "Multiply these numbers",
        a=10,
        b=5
    )

    # Test 2: Square
    agent(
        "Calculate the square",
        a=8
    )

    # Test 3: Web Search
    agent(
        "Search for Python programming tutorials",
        query="Python programming tutorials for beginners"
    )