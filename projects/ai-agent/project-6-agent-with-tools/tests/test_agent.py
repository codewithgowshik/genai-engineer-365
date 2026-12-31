import unittest
from app.tools.calculator import calculate
from app.agent.planner import select_tool

class CalculatorTests(unittest.TestCase):
    def test_multiplication(self):
        self.assertEqual(calculate("25 * 40"), 1000)

    def test_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_rejects_python_code(self):
        with self.assertRaises((ValueError, SyntaxError)):
            calculate("__import__('os').system('echo unsafe')")

class ToolSelectionTests(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(select_tool("calculate 25 * 40"), ("calculator", "25 * 40"))

    def test_search(self):
        self.assertEqual(select_tool("search Python frameworks")[0], "web_search")

    def test_api(self):
        self.assertEqual(select_tool("get post 10"), ("api_tool", 10))

if __name__ == "__main__":
    unittest.main()
