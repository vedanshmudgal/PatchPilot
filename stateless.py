from openai import OpenAI
from agent.config import API_KEY, BASE_URL, MODEL

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def ask(messages):
    response = client.chat.completions.create(model=MODEL, messages=messages)
    return response

# Call 1: tell it your name
messages1 = [
    {"role": "user", "content": "My name is Rahul. Remember it."},
]
r1 = ask(messages1)
print("Call 1 reply:", r1.choices[0].message.content)
print("Call 1 tokens:", r1.usage)

# Call 2: a fresh list, with no history
messages2 = [
    {"role": "user", "content": "What is my name?"},
]
r2 = ask(messages2)
print("Call 2 reply:", r2.choices[0].message.content)
print("Call 2 tokens:", r2.usage)

# Call 3: send the earlier conversation plus the new question
messages3 = [
    {"role": "user", "content": "My name is Rahul. Remember it."},
    {"role": "assistant", "content": r1.choices[0].message.content},
    {"role": "user", "content": "What is my name?"},
]
r3 = ask(messages3)
print("Call 3 reply:", r3.choices[0].message.content)
print("Call 3 tokens:", r3.usage)