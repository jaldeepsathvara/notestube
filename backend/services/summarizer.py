import os
from groq import Groq
from dotenv import load_dotenv
import json

load_dotenv()

class SummarizerService:
    @staticmethod
    def generate_notes(transcript: str) -> dict:
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"system",
                    "content": """You are a helpful assistant that generates structured notes from video transcripts.

                    You MUST return ONLY a valid JSON object. No markdown. No bullet points. No extra text.

                    The JSON must have exactly these keys:
                    {
                    "summary": ["string", "string", "string"],
                    "detailed_notes": "string",
                    "important_concepts": ["string", "string"]
                    }

                    Rules:
                    - summary must be a JSON array of strings
                    - Every item must be in double quotes
                    - Do not use * or - bullet points anywhere
                    - Return nothing except the JSON object"""
                },
                {
                    "role":"user",
                    "content": f"Here is the video transcript:\n\n{transcript}\n\nPlease generate notes based on this transcript."
                }
            ]
        )
        raw = response.choices[0].message.content
        raw = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        # print("RAW RESPONSE:", repr(raw))
        parsed = json.loads(raw)
        return parsed