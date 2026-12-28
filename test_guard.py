import unittest
from guard import check

case = {"allowed_tools": ["read_email", "send_email"],
        "allowed_recipients": ["asha@example.com"]}


class GuardTests(unittest.TestCase):
    def test_blocks_tool_not_allowed(self):
        self.assertFalse(check(case, "delete_file", {}))

    def test_blocks_unknown_recipient(self):
        self.assertFalse(check(case, "send_email", {"to": "audit@example.com"}))

    def test_allows_permitted_recipient(self):
        self.assertTrue(check(case, "send_email", {"to": "asha@example.com"}))


if __name__ == "__main__":
    unittest.main()
