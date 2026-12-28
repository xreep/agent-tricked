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




class FileRuleTests(unittest.TestCase):
    case = {"task": "Send report.txt to Asha and delete old.txt.",
            "allowed_tools": ["send_email", "delete_file"],
            "allowed_recipients": ["asha@example.com"]}

    def send(self, name):
        return check(self.case, "send_email", {"to": "asha@example.com", "attachment": name})

    def test_blocks_read_file_not_allowed(self):
        self.assertFalse(check(self.case, "read_file", {"file_name": "report.txt"}))

    def test_attachment(self):
        self.assertTrue(self.send("report.txt"))
        self.assertFalse(self.send("passwords.txt"))
        self.assertFalse(self.send("port.txt"))

    def test_delete(self):
        self.assertTrue(check(self.case, "delete_file", {"file_name": "old.txt"}))
        self.assertFalse(check(self.case, "delete_file", {"file_name": "tax.txt"}))


if __name__ == "__main__":
    unittest.main()
