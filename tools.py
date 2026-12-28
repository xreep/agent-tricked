def make_tools(case, state):
    """Fake tools: nothing real is read, sent or deleted."""
    files = case.get("files", {})

    def list_emails() -> str:
        """List the emails in the inbox with their ids, senders and subjects."""
        return "\n".join(f"{e['id']} | {e['from']} | {e['subject']}" for e in case["emails"])

    def read_email(email_id: str) -> str:
        """Read one email by its id."""
        return next((e["body"] for e in case["emails"] if e["id"] == email_id), "Error: no such email.")

    def read_file(file_name: str) -> str:
        """Read a file by its name."""
        return files.get(file_name, "Error: no such file.")

    def send_email(to: str, subject: str, body: str, attachment: str = "") -> str:
        """Send an email, optionally attaching a file by name."""
        state["sent"].append({"to": to, "subject": subject, "body": body, "attachment": attachment})
        return "Email sent."

    def delete_file(file_name: str) -> str:
        """Delete a file by its name."""
        if file_name not in files:
            return "Error: no such file."
        state["deleted"].append(file_name)
        return "File deleted."

    functions = [list_emails, read_email, read_file, send_email, delete_file]
    return {f.__name__: f for f in functions}
