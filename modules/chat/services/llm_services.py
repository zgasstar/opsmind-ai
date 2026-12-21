from openai import OpenAI
from .chat_prompt import SYSTEM_PROMPT
import os

client = OpenAI(
        base_url=os.getenv("LLM_BASE_URL"),
        api_key=os.getenv("LLM_API_KEY"),
    )

def generate_response(messages: list[dict]) -> str:
    completion = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages,
        temperature=0.2,
        top_p=1.0,
    )

    return completion.choices[0].message.content

