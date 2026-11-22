from pathlib import Path
from openai import OpenAI
import os
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[3]/".env"
load_dotenv(env_path)
openrouter_client = OpenAI(
    api_key = os.getenv("OPENROUTER_API_KEY"),
    base_url = "https://openrouter.ai/api/v1"
)
print("Open router key loaded :" , bool(os.getenv("OPENROUTER_API_KEY")))
def claude_fallback(prompt:str):
    response = openrouter_client.chat.completions.create(
        model="anthropic/claude-haiku-5.5",
        messages=[
            {   "role":"user",
                "content":prompt
        
            }
        ]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    claude_fallback("Hello")