import time
from openai import OpenAI, InternalServerError, RateLimitError
from agent.config import API_KEY, BASE_URL, MODEL

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


def ask(messages, retries=4):
    """Call the model with the full message list, retrying on temporary errors."""
    for attempt in range(retries):
        try:
            return client.chat.completions.create(model=MODEL, messages=messages)
        except (InternalServerError, RateLimitError) as e:
            wait = 2 ** attempt
            print(f"[{type(e).__name__}] retrying in {wait}s...")
            time.sleep(wait)
    raise RuntimeError("LLM call failed after retries")


# The memory of the conversation lives in this one list.
messages = [
    {"role": "system", "content": "You are a helpful assistant. Keep answers short."},
]

print("Chat started. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "quit":
        break

    # 1. Add the user's message to the history
    messages.append({"role": "user", "content": user_input})

    # 2. Send the ENTIRE history to the model
    response = ask(messages)
    reply = response.choices[0].message.content

    # 3. Add the model's reply to the history
    messages.append({"role": "assistant", "content": reply})

    print(f"Assistant: {reply}")
    print(f"  [messages: {len(messages)} | prompt_tokens: {response.usage.prompt_tokens} "
          f"| total_tokens: {response.usage.total_tokens}]\n")