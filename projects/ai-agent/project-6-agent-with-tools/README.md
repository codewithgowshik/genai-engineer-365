# Project 6 — AgentX: Agent with Tools

AgentX is a beginner-friendly Python project demonstrating a basic tool-using agent.

## Current capabilities
- Routes calculation requests to a restricted calculator.
- Routes research requests to a web-search tool.
- Retrieves posts from JSONPlaceholder.
- Tracks the request, selected tool, result, status, and execution steps.

**Note:** Tool selection currently uses rule-based keyword routing. This version is not yet LLM-powered and does not use LangGraph.

## Setup
```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
Run from the project root:
```bash
python app/main.py
```
Try `calculate 25 * 40`, `search Python frameworks`, or `get post 10`.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Core loop
1. Receive the request.
2. Select a tool in `planner.py`.
3. Execute it through `executor.py`.
4. Store the result and status in `AgentState`.
5. Format the response.

## Limitations
- Keyword routing can misclassify ambiguous requests.
- Search snippets should be independently verified.
- Only one tool is selected per request; multi-step orchestration is a future improvement.
- No LLM or LangGraph integration has been added yet.
