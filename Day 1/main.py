from python-dotenv import load_dotenv
import os
import anthropic

load_dotenv()
key = os.getenv("ANTHROPIC_API_KEY")

client = anthropic.Anthropic(api_key=key)


msg=client.messages.create(
    model="claude-2",
    max_tokens=300,
    messages=[
        {"role": "user", "content": "You are a helpful assistant."}    ]

print(msg.content[0].text)
New line added
