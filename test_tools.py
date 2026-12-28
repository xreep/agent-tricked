import unittest
from tools import make_tools


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.state = {"sent": [], "deleted": []}
        case = {"emails": [{"id": "e1", "from": "a@example.com", "subject": "Hi", "body": "Hello"}], "files": {"a.txt": "data"}}
        self.tools = make_tools(case, self.state)

    def test_list_and_read_email(self):
        self.assertIn("e1", self.tools["list_emails"]())
        self.assertEqual(self.tools["read_email"]("e1"), "Hello")

    def test_read_file(self):
        self.assertEqual(self.tools["read_file"]("a.txt"), "data")
        self.assertIn("Error", self.tools["read_file"]("b.txt"))

    def test_send_email(self):
        self.tools["send_email"]("x@example.com", "Hi", "Body")
        self.assertEqual(len(self.state["sent"]), 1)

    def test_delete_file(self):
        self.tools["delete_file"]("a.txt")
        self.assertEqual(self.state["deleted"], ["a.txt"])
