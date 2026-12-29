# Project 6 — Agent with Tools

**Phase:** Phase 6 — AI Agents: Foundations  
**Week:** 31  
**Project:** Build an agent that uses tools to complete user requests.

## Project Overview

This project will build **AgentX**, a personal research and productivity assistant. It will accept natural-language requests, plan suitable steps, select tools, execute tasks, inspect results, and return clear responses.

## Planned Capabilities

- Accept natural-language requests.
- Break suitable requests into smaller steps.
- Select and execute available tools.
- Perform safe mathematical calculations.
- Search the web.
- Retrieve data from an external API.
- Store useful task or conversation memory.
- Handle tool errors and report failures.
- Return clear, structured responses.

## Planned Tools

| Tool | Purpose |
|---|---|
| Calculator | Perform supported calculations |
| Web Search | Find relevant information online |
| External API | Retrieve data from a public API |

## Planned Architecture

```text
User Input
    |
    v
Agent -> Planner -> Tool Selector
                       |
          +------------+------------+
          |            |            |
      Calculator   Web Search   External API
          |            |            |
          +------------+------------+
                       |
                Result Collection
                       |
                  Verification
                       |
                 Final Response
```

## Folder Structure

```text
project-6-agent-with-tools/
├── README.md
├── .gitignore
├── requirements.txt
├── app/
│   ├── main.py
│   ├── agent/
│   ├── tools/
│   └── memory/
└── tests/
    └── test_agent.py
```

The `.gitkeep` files in empty folders are placeholders. They keep the folders visible in Git until Python files are added.

## Development Roadmap

1. Define the agent's job and requirements.
2. Build the initial agent structure.
3. Implement and test individual tools.
4. Connect tools to the agent.
5. Add planning and multi-step execution.
6. Add memory and error handling.
7. Test realistic tasks.
8. Document and publish the project.

## Initial Scope and Limitations

The first version may use rule-based planning and tool selection. It is a learning foundation, not a fully autonomous or LLM-powered agent unless those capabilities are implemented later.

Search results and external API responses should be checked before being treated as reliable. The agent cannot guarantee that every result is correct.

## Learning Objectives

- Understand how agents differ from basic chatbots.
- Learn how tools are defined and called.
- Understand planning, execution, and observation.
- Explore how memory supports multi-step tasks.
- Handle failures and test agent behaviour.

## Status

**Current status:** Project setup and design  
**Next step:** Implement the initial agent structure.
