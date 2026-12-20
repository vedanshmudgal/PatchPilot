from openai import OpenAI
from agent.config import API_KEY,BASE_URL,MODEL

client=OpenAI(api_key=API_KEY,base_url=BASE_URL)

messages=[
    {
        "role":"system","content":"You are a helpful assisstant"
    },
    {
        "role": "user", "content": "Say hello in one sentence."
    }
]
response = client.chat.completions.create(model=MODEL, messages=messages)

print(response.choices[0].message.content)