from tools.calculator import calculate
from tools.web_search import search_web
from tools.api_tool import get_post

TOOLS = {
    "calculator": calculate,
    "web_search": search_web,
    "api_tool": get_post,
}

def execute_tool(tool_name, tool_input):
    if tool_name not in TOOLS:
        raise ValueError(f"Unknown tool: {tool_name}")
    return TOOLS[tool_name](tool_input)
