# Day 194: Add a Second Tool
# AI Agents - Phase 6


# ==================================
# 1. Define Tools
# ==================================

# Tool 1: Calculator
def calculator(a, b):
    return a * b


# Tool 2: Square
def square(a):
    return a * a


# ==================================
# 2. Reason: Select the Correct Tool
# ==================================

def reason(task):

    task = task.lower()

    if "multiply" in task:
        return "calculator"

    elif "square" in task:
        return "square"

    else:
        return "unknown"


# ==================================
# 3. Act: Execute the Selected Tool
# ==================================

def act(tool, a, b=None):

    if tool == "calculator":
        return calculator(a, b)

    elif tool == "square":
        return square(a)

    else:
        return None


# ==================================
# 4. Observe: Receive Tool Output
# ==================================

def observe(result):

    print("Observation:", result)

    return result


# ==================================
# 5. Agent: Control the Workflow
# ==================================

def agent(task, a, b=None):

    print("\nGoal:", task)

    # Reason
    selected_tool = reason(task)

    print("Selected tool:", selected_tool)

    # Check whether a suitable tool exists
    if selected_tool == "unknown":
        print("No suitable tool found.")
        return

    # Act
    result = act(selected_tool, a, b)

    # Observe
    observation = observe(result)

    # Feedback
    if observation is not None:
        print("Feedback: Tool executed successfully.")
        print("Final answer:", observation)

    else:
        print("Feedback: Tool execution failed.")


# ==================================
# 6. Test the Agent
# ==================================

agent("Multiply these numbers", 10, 5)

agent("Calculate the square", 8)

agent("Find the cube", 3)