import os 
from openai import OpenAI

def ask_eva_ai(prompt: str) -> str:

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    return "Set  OPENAI_API_KEY in env to enable live AI replies"

Client = OpenAI(api_key=api_key)
res = client.responses.create(model = "gpt-4o-mini", input=prompt)
return res.output_text
