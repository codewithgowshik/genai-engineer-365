from dataclasses import dataclass, field
from typing import Any

@dataclass
class AgentState:
    user_request: str
    selected_tool: str | None = None
    tool_input: str | int | None = None
    result: Any = None
    status: str = "pending"
    steps: list[str] = field(default_factory=list)
    error: str | None = None
