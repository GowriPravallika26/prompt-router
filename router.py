import os
from groq import Groq
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPTS

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def route_and_respond(message: str, intent_data: dict):

    intent = intent_data.get("intent")

    if intent == "unclear":
        return "Are you asking for help with coding, data analysis, writing, or career advice?"

    system_prompt = SYSTEM_PROMPTS.get(intent)

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:

        return "Error generating response."