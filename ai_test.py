import ollama

response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {
            "role": "user",
            "content": "Explain Python in 2 simple sentences."
        }
    ]
)

print(response["message"]["content"])