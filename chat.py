import ollama

while True:
    prompt = input("You: ")

    if prompt.lower() == "exit":
        break

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nBot:", response["message"]["content"])
    print()