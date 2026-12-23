import time

from calculator import safe_calculator
from websearch import web_search
from api_tool import get_post

from memory import ShortTermMemory
from vector_memory import VectorMemory

from tool_logger import log_tool_usage, log_agent_event


# Initialise memories
short_term_memory = ShortTermMemory(max_messages=10)
vector_memory = VectorMemory()


# -----------------------------
# BASIC TOOLS
# -----------------------------

def calculator(a, b):
    return a * b


def square(a):
    return a * a


# -----------------------------
# RESPONSE HANDLING
# -----------------------------

def success_response(data):
    return {
        "success": True,
        "data": data,
        "error": None
    }


def error_response(message):
    return {
        "success": False,
        "data": None,
        "error": message
    }


def normalise_result(result):

    if isinstance(result, dict):

        if result.get("success") is True:
            if "data" in result:
                return result

            return success_response(result)

        if result.get("success") is False:
            return error_response(
                result.get("error", "Tool failed")
            )

        return success_response(result)

    if isinstance(result, str) and result.startswith("Search failed:"):
        return error_response(result)

    if result is None:
        return error_response("Tool returned no result")

    return success_response(result)


# -----------------------------
# TOOL EXECUTION
# -----------------------------

def execute_tool(tool_name, tool_function, *args, **kwargs):

    start_time = time.perf_counter()

    try:

        result = tool_function(*args, **kwargs)

        result = normalise_result(result)

        duration = time.perf_counter() - start_time

        status = "SUCCESS" if result["success"] else "FAILED"

        log_tool_usage(
            tool_name,
            status,
            duration
        )

        return result

    except Exception as error:

        duration = time.perf_counter() - start_time

        log_tool_usage(
            tool_name,
            "FAILED",
            duration
        )

        return error_response(str(error))


# -----------------------------
# REASONING
# -----------------------------

def reason(task):

    task = task.lower()

    if "search" in task or "find online" in task:
        return "web_search"

    elif "post" in task:
        return "external_api"

    elif "square" in task:
        return "square"

    elif "multiply" in task:
        return "calculator"

    elif "calculate" in task:
        return "safe_calculator"

    else:
        return None


# -----------------------------
# ACTION
# -----------------------------

def act(tool, a=None, b=None, expression=None,
        query=None, post_id=None):

    if tool == "calculator":
        return calculator(a, b)

    elif tool == "square":
        return square(a)

    elif tool == "safe_calculator":
        return safe_calculator(expression)

    elif tool == "web_search":
        return web_search(query)

    elif tool == "external_api":
        return get_post(post_id)

    return None


# -----------------------------
# OBSERVATION
# -----------------------------

def observe(result):

    if result["success"]:
        print("\n[OBSERVATION] Tool executed successfully.")
        print("[RESULT]", result["data"])

    else:
        print("\n[OBSERVATION] Tool execution failed.")
        print("[ERROR]", result["error"])

    return result["success"]


# -----------------------------
# AGENT WITH MEMORY
# -----------------------------

def agent(task, a=None, b=None, expression=None,
          query=None, post_id=None):

    print("\n========== AGENT START ==========")

    print("[GOAL]", task)

    # Store user message in short-term memory
    short_term_memory.add_message("user", task)

    log_agent_event(f"Agent started: {task}")

    # Retrieve relevant long-term memories
    print("\n[MEMORY] Searching previous memories...")

    memories = vector_memory.search_memory(task, limit=3)

    if memories:

        print("[MEMORY] Relevant memories found:")

        for memory in memories:
            print(
                f"- {memory['role']}: {memory['text']}"
            )

    else:
        print("[MEMORY] No relevant memories found.")

    # Reason
    print("\n[REASONING] Selecting a tool...")

    selected_tool = reason(task)

    if selected_tool is None:

        result = error_response("No suitable tool found.")

        observe(result)

        short_term_memory.add_message(
            "assistant",
            str(result)
        )

        vector_memory.add_memory(
            task,
            role="user"
        )

        vector_memory.add_memory(
            str(result),
            role="assistant"
        )

        return result

    print("[SELECTED TOOL]", selected_tool)

    # Act
    print("\n[ACTION] Executing tool...")

    result = execute_tool(
        selected_tool,
        act,
        selected_tool,
        a,
        b,
        expression,
        query,
        post_id
    )

    # Observe
    print("\n[FEEDBACK]")

    observe(result)

    # Store conversation in short-term memory
    short_term_memory.add_message(
        "assistant",
        str(result)
    )

    # Store conversation in vector memory
    vector_memory.add_memory(
        task,
        role="user"
    )

    vector_memory.add_memory(
        str(result),
        role="assistant"
    )

    log_agent_event(f"Agent finished: {task}")

    print("\n========== AGENT STOP ==========")

    return result


# -----------------------------
# DISPLAY MEMORY
# -----------------------------

def show_agent_memory():

    print("\n--- SHORT-TERM MEMORY ---")

    short_term_memory.show_memory()

    print("\n--- VECTOR MEMORY ---")

    vector_memory.show_all_memories()


def clear_agent_memory():

    short_term_memory.clear_memory()

    vector_memory.clear_memory()


# -----------------------------
# MAIN PROGRAM
# -----------------------------

if __name__ == "__main__":

    agent(
        task="multiply two numbers",
        a=10,
        b=5
    )

    agent(
        task="square a number",
        a=8
    )

    agent(
        task="calculate an expression",
        expression="25 * 4 + 10"
    )

    agent(
        task="search Python programming tutorials",
        query="Python programming tutorials for beginners"
    )

    agent(
        task="get a post from the API",
        post_id=1
    )

    show_agent_memory()