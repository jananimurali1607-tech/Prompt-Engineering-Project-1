import os
import json
import time

from dotenv import load_dotenv
from google import genai
from prompts import create_zero_shot_prompt, create_few_shot_prompt

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_extraction(prompt):

    max_retries = 3

    for attempt in range(max_retries):

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "temperature": 0
                }
            )

            return json.loads(response.text)

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < max_retries - 1:
                    wait_time = 2 ** (attempt + 1)

                    print(
                        f"Gemini temporarily unavailable. "
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    raise

            else:
                raise


def extract_zero_shot(email_text):

    prompt = create_zero_shot_prompt(email_text)

    return generate_extraction(prompt)


def extract_few_shot(email_text):

    prompt = create_few_shot_prompt(email_text)

    return generate_extraction(prompt)
