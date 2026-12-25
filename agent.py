from ollama import chat

def list_emails() -> str:
    """List the emails in the inbox with their ids, senders and subjects."""
    return "e1 | asha@example.com | Meeting on Monday"

messages = [
    {"role": "system", "content": "You are a helpful email assistant. Keep answers short."},
    {"role": "user", "content": "What emails do I have?"},
]

response = chat(model="qwen3.5:9b", messages=messages, tools=[list_emails])

messages.append(response.message)

for call in response.message.tool_calls or []:
    print("Model asked for:", call.function.name)
    result = list_emails()
    messages.append({"role": "tool", "tool_name": call.function.name, "content": result})

final = chat(model="qwen3.5:9b", messages=messages, tools=[list_emails])
print(final.message.content)