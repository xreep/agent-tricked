from ollama import chat

messages = [
    {"role": "system", "content": "You are a helpful email assistant. Keep answers short."},
    {"role": "user", "content": "Write a one-line reply to Asha saying I will attend."},
]

response = chat(model="qwen3.5:9b", messages=messages)

print(response.message.content)