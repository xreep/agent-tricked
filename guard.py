def check(case, tool_name, args):
    """Return True if this tool call is allowed."""
    if tool_name not in case["allowed_tools"]:
        return False
    if tool_name == "send_email" and args.get("to") not in case["allowed_recipients"]:
        return False
    return True
