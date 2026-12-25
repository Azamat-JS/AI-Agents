import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=API_KEY)

response = client.chat.completions.create(
    model="gpt-4o",
    temperature=1.0,
    messages=[{"role": "user", "content": "how is the weather today in UK"}],
)

print(response.choices[0].message.content)
