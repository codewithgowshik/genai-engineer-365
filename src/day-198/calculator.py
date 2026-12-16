import ast
import operator


# Only these mathematical operations are allowed.
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluate_node(node):
    """
    Safely evaluate an approved mathematical expression.
    """

    # Allow numbers only.
    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")

        if abs(node.value) > 1_000_000_000:
            raise ValueError("Number is too large.")

        return node.value

    # Allow mathematical operations.
    if isinstance(node, ast.BinOp):
        operator_type = type(node.op)

        if operator_type not in ALLOWED_OPERATORS:
            raise ValueError("This operator is not allowed.")

        left = evaluate_node(node.left)
        right = evaluate_node(node.right)

        # Prevent excessively large calculations.
        if operator_type is ast.Pow:
            if abs(right) > 100:
                raise ValueError("Exponent is too large.")

        result = ALLOWED_OPERATORS[operator_type](left, right)

        if isinstance(result, (int, float)):
            if abs(result) > 1_000_000_000:
                raise ValueError("Result is too large.")

        return result

    # Allow positive and negative numbers.
    if isinstance(node, ast.UnaryOp):
        operator_type = type(node.op)

        if operator_type not in ALLOWED_OPERATORS:
            raise ValueError("This operation is not allowed.")

        value = evaluate_node(node.operand)

        return ALLOWED_OPERATORS[operator_type](value)

    # Reject everything else.
    raise ValueError("Invalid mathematical expression.")


def safe_calculator(expression):
    """
    Public calculator tool for the AI agent.
    """

    if not isinstance(expression, str) or not expression.strip():
        return {
            "success": False,
            "error": "Please enter a mathematical expression."
        }

    if len(expression) > 100:
        return {
            "success": False,
            "error": "Expression is too long."
        }

    try:
        tree = ast.parse(expression, mode="eval")

        result = evaluate_node(tree.body)

        if isinstance(result, float):
            if not __import__("math").isfinite(result):
                raise ValueError("Result is not finite.")

        return {
            "success": True,
            "expression": expression,
            "result": result
        }

    except ZeroDivisionError:
        return {
            "success": False,
            "error": "Cannot divide by zero."
        }

    except (ValueError, TypeError, OverflowError, SyntaxError):
        return {
            "success": False,
            "error": "Invalid or unsupported mathematical expression."
        }


# Test the calculator independently.
if __name__ == "__main__":

    test_expressions = [
        "10 + 20",
        "50 * 5",
        "100 / 4",
        "2 ** 3",
        "10 / 0",
        "import os",
        "2 + 3 * 4"
    ]

    for expression in test_expressions:
        print(f"\nExpression: {expression}")
        print(safe_calculator(expression))