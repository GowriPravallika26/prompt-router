import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CLASSIFIER_PROMPT = """
You are an intent classifier.

Classify the user's message into exactly one of these labels:

code
data
writing
career
unclear

Return ONLY valid JSON.

Format exactly like this:
{"intent":"code","confidence":0.90}

Do not include explanations.
Do not include markdown.
Do not include extra text.
"""


def classify_intent(message: str):

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": CLASSIFIER_PROMPT},
                {"role": "user", "content": message}
            ],
            temperature=0
        )

        content = response.choices[0].message.content

        if not content:
            return {"intent": "unclear", "confidence": 0.0}

        content = content.strip()
        content = content.replace("```json", "").replace("```", "").strip()

        content = content.replace("```json", "").replace("```", "").strip()

        if not content:
            return {"intent": "unclear", "confidence": 0.0}

        parsed = json.loads(content)

        return {
            "intent": parsed.get("intent", "unclear"),
            "confidence": float(parsed.get("confidence", 0.0))
        }

    except Exception as e:

        print("Classifier error:", e)

        return {
            "intent": "unclear",
            "confidence": 0.0
        }