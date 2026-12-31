import ast
import math
import operator

OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub,
    ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod,
    ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos,
}

def _evaluate(node):
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        left, right = _evaluate(node.left), _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large.")
        result = OPS[type(node.op)](left, right)
        if not math.isfinite(result) or abs(result) > 1_000_000_000:
            raise ValueError("Result is outside the permitted range.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_evaluate(node.operand))
    raise ValueError("Unsupported mathematical expression.")

def calculate(expression):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression cannot be empty.")
    if len(expression) > 100:
        raise ValueError("Expression is too long.")
    return _evaluate(ast.parse(expression, mode="eval"))
