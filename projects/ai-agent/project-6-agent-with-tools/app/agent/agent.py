from agent.state import AgentState
from agent.planner import select_tool
from agent.executor import execute_tool

class Agent:
    def run(self, user_request: str) -> str:
        state = AgentState(user_request=user_request, status="running")
        state.steps.append("Received request")
        try:
            tool_name, tool_input = select_tool(user_request)
            state.selected_tool = tool_name
            state.tool_input = tool_input
            state.steps.append(f"Selected {tool_name}")
            state.result = execute_tool(tool_name, tool_input)
            state.status = "completed"
            state.steps.append("Tool execution completed")
            return self._format_result(state)
        except Exception as exc:
            state.status = "failed"
            state.error = str(exc)
            state.steps.append("Execution failed")
            return f"Task failed: {state.error}"

    @staticmethod
    def _format_result(state):
        if state.selected_tool == "calculator":
            return f"Calculation result: {state.result}"
        if state.selected_tool == "api_tool":
            p = state.result
            return f"Post {p['id']}\\nTitle: {p['title']}\\nBody: {p['body']}"
        if state.selected_tool == "web_search":
            if not state.result:
                return "No search results found."
            return "\\n".join(
                f"{i}. {r['title']}\\n   {r['url']}\\n   {r['description']}"
                for i, r in enumerate(state.result, 1)
            )
        return str(state.result)
