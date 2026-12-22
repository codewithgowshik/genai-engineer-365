import time

from calculator import safe_calculator
from websearch import web_search
from api_tool import get_post

from memory import ShortTermMemory
from tool_logger import log_tool_usage, log_agent_event


# ==========================================
# 1. INITIALISE SHORT-TERM MEMORY
# ==========================================

memory = ShortTermMemory(max_messages=10)


# ==========================================
# 2. BASIC CALCULATOR TOOLS
# ==========================================

def calculator(a, b):
    return a * b


def square(a):
    return a * a


# ==========================================
# 3. STANDARD TOOL RESPONSES
# ==========================================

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


# ==========================================
# 4. NORMALISE TOOL RESULTS
# ==========================================

def normalise_result(result):

    if isinstance(result, dict):

        if result.get("success") is False:
            return error_response(
                result.get("error", "Tool execution failed.")
            )

        if result.get("success") is True:

            if "data" in result:
                return result

            data = {
                key: value
                for key, value in result.items()
                if key != "success"
            }

            return success_response(data)

    if isinstance(result, list):

        if not result:
            return error_response("No results found.")

        return success_response(result)

    if isinstance(result, str):

        if result.startswith("Search failed:"):
            return error_response(result)

        return success_response(result)

    if isinstance(result, (int, float)) and not isinstance(result, bool):
        return success_response(result)

    if result is None:
        return error_response("Tool returned no result.")

    return error_response("Unexpected tool response format.")


# ==========================================
# 5. EXECUTE TOOL WITH LOGGING
# ==========================================

def execute_tool(tool_name, tool_function, *args, **kwargs):

    print(f"\n[TOOL] Executing: {tool_name}")

    start_time = time.perf_counter()

    try:

        raw_result = tool_function(*args, **kwargs)

        result = normalise_result(raw_result)

        duration = time.perf_counter() - start_time

        status = "SUCCESS" if result["success"] else "FAILED"

        log_tool_usage(
            tool_name,
            status,
            duration
        )

        print(f"[TOOL] Status: {status}")
        print(f"[TOOL] Duration: {duration:.2f}s")

        return result

    except Exception:

        duration = time.perf_counter() - start_time

        log_tool_usage(
            tool_name,
            "FAILED",
            duration
        )

        return error_response(
            "Unexpected tool execution failure."
        )


# ==========================================
# 6. REASON - SELECT TOOL
# ==========================================

def reason(task):

    task = task.lower().strip()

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

    return None


# ==========================================
# 7. ACT - EXECUTE SELECTED TOOL
# ==========================================

def act(
    tool,
    a=None,
    b=None,
    expression=None,
    query=None,
    post_id=None
):

    if tool == "calculator":

        return execute_tool(
            "Calculator",
            calculator,
            a,
            b
        )

    elif tool == "square":

        return execute_tool(
            "Square",
            square,
            a
        )

    elif tool == "safe_calculator":

        return execute_tool(
            "Safe Calculator",
            safe_calculator,
            expression
        )

    elif tool == "web_search":

        return execute_tool(
            "Web Search",
            web_search,
            query
        )

    elif tool == "external_api":

        return execute_tool(
            "External API",
            get_post,
            post_id
        )

    return error_response("Unknown tool selected.")


# ==========================================
# 8. OBSERVE - CHECK TOOL RESULT
# ==========================================

def observe(result):

    print("\n[OBSERVATION]")

    if result["success"]:

        print("Tool executed successfully.")
        print("Result:", result["data"])

        return True

    print("Tool execution failed.")
    print("Error:", result["error"])

    return False


# ==========================================
# 9. AGENT WITH SHORT-TERM MEMORY
# ==========================================

def agent(
    task,
    a=None,
    b=None,
    expression=None,
    query=None,
    post_id=None
):

    print("\n================================")
    print("[AGENT] New task received")
    print("================================")

    memory.add_message("user", task)

    log_agent_event(f"Agent received task: {task}")

    print("[GOAL]", task)

    tool = reason(task)

    if tool is None:

        result = error_response(
            "No suitable tool found."
        )

        print("[REASON] No suitable tool found.")

    else:

        print("[REASON] Selected tool:", tool)

        result = act(
            tool,
            a=a,
            b=b,
            expression=expression,
            query=query,
            post_id=post_id
        )

    successful = observe(result)

    memory.add_message(
        "assistant",
        str(result)
    )

    if successful:
        print("[FEEDBACK] Task completed successfully.")
    else:
        print("[FEEDBACK] Task failed.")

    print("[STOP] Agent execution finished.")

    log_agent_event(
        f"Agent finished task. Success: {successful}"
    )

    return result


# ==========================================
# 10. DISPLAY MEMORY
# ==========================================

def show_agent_memory():

    print("\n========== SHORT-TERM MEMORY ==========")

    memory.show_memory()


# ==========================================
# 11. CLEAR MEMORY
# ==========================================

def clear_agent_memory():

    memory.clear_memory()

    print("[MEMORY] Conversation history cleared.")


# ==========================================
# 12. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    agent(
        task="multiply",
        a=10,
        b=5
    )

    agent(
        task="square",
        a=8
    )

    agent(
        task="calculate",
        expression="25 * 4 + 10"
    )

    agent(
        task="search Python tutorials",
        query="Python tutorials for beginners"
    )

    agent(
        task="get post information",
        post_id=1
    )

    show_agent_memory()