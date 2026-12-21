
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Load the .env file from the project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


def format_sources(context):
    sources = "\n\nSupporting evidence:\n"

    for index, result in enumerate(context, start=1):
        text = result.get("text", "").strip()
        source = result.get("source", "unknown")
        page = result.get("page_number")

        if not text:
            continue

        sources += f"\n{index}. {text}\n"
        sources += f"Source: {source}"

        if page is not None:
            sources += f", Page: {page}"

        sources += "\n"

    return sources


def generate_response(question, context):

    if not context:
        return (
            "Sorry, no relevant information was found "
            "in the uploaded documents."
        )

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        answer = (
            "Gemini API key was not found. "
            "Showing retrieved document evidence instead."
        )
        return answer + format_sources(context)

    try:
        client = genai.Client(api_key=api_key)

        evidence = "\n\n".join(
            item.get("text", "").strip()
            for item in context
            if item.get("text", "").strip()
        )

        prompt = f"""
You are an assistant for a document-based knowledge
retrieval platform.

Answer the user's question using ONLY the evidence
provided below.

Rules:
1. Do not invent facts.
2. Do not use outside knowledge.
3. If the evidence is insufficient, clearly say so.
4. Give a clear and simple answer.

Question:
{question}

Retrieved evidence:
{evidence}

Answer:
"""

        interaction = client.interactions.create(
            model="gemini-3.8-flash",
            input=prompt,
            store=False
        )

        answer = interaction.output_text.strip()

        if not answer:
            raise ValueError("Gemini returned an empty response.")

        return answer + format_sources(context)

    except Exception as error:
        print("GEMINI ERROR TYPE:", type(error).__name__)
        print("GEMINI ERROR MESSAGE:", str(error)[:500])

        answer = (
            "Gemini generation was unsuccessful. "
            "Showing retrieved document evidence instead."
    )

    return answer + format_sources(context)