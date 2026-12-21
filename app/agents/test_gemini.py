
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
project_root = Path(__file__).resolve().parents[2]
load_dotenv(project_root / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: API key not found.")
else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.interactions.create(
            model="gemini-3.8-flash",
            input="Reply with: Gemini connection successful",
            store=False
        )

        print("SUCCESS!")
        print(response.output_text)

    except Exception as error:
        message = str(error).replace(api_key, "[REDACTED]")
        print("ERROR TYPE:", type(error).__name__)
        print("ERROR MESSAGE:", message)
