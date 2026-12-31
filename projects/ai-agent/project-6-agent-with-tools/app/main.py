from agent.agent import Agent

def main():
    agent = Agent()
    print("AgentX — Personal AI Assistant")
    print("Examples: calculate 25 * 40 | search Python frameworks | get post 10")
    print("Type 'exit' to quit.\n")
    while True:
        request = input("You: ").strip()
        if request.lower() in {"exit", "quit"}:
            break
        if request:
            print(f"AgentX: {agent.run(request)}\n")

if __name__ == "__main__":
    main()
