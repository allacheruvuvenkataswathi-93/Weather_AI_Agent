from openai import OpenAI
from config import OPENROUTER_API_KEY

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)

def analyze_weather(weather):
    prompt = f"""
You are an AI weather trading analyst.

Analyze this weather data:

{weather}

Answer:
1. Rain probability (Low/Medium/High)
2. Trading Decision (BUY or SELL)
3. Confidence (0-100%)
4. Short explanation
"""

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content