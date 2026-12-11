# Day 194: Multi-Tool Agent
# Goal: Select and execute the correct tool based on a task.


# ==================================
# 1. Define Tools
# ==================================

def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def square(a):
    return a * a


# ==================================
# 2. Reasoning: Select the Tool
# ==================================

def reason(task):
    task = task.lower()

    if "add" in task:
        return "add"

    elif "multiply" in task:
        return "multiply"

    elif "square" in task:
        return "square"

    else:
        return "unknown"


# ==================================
# 3. Action: Execute the Tool
# ==================================

def act(tool, a, b=None):

    if tool == "add":
        return add(a, b)

    elif tool == "multiply":
        return multiply(a, b)

    elif tool == "square":
        return square(a)

    else:
        return "Unknown tool"


# ==================================
# 4. Observation: Check the Result
# ==================================

def observe(result):
    print("Observation:", result)
    return result


# ==================================
# 5. Agent: Complete the Task
# ==================================

def agent(task, a, b=None, max_iterations=3):

    print("\nGoal:", task)

    for iteration in range(1, max_iterations + 1):

        print("\nIteration:", iteration)

        # Reason
        selected_tool = reason(task)
        print("Selected tool:", selected_tool)

        # Stop if no suitable tool exists
        if selected_tool == "unknown":
            print("No suitable tool found.")
            break

        # Act
        result = act(selected_tool, a, b)

        # Observe
        observation = observe(result)

        # Final answer
        print("Task completed!")
        print("Final answer:", observation)
        break

    else:
        print("Maximum iterations reached.")


# ==================================
# 6. Test the Agent
# ==================================

agent("Add these numbers", 10, 20)

agent("Multiply these numbers", 6, 7)

agent("Calculate the square", 8)
