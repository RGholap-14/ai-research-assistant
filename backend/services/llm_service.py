from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def get_ai_response(
    user_message: str,
    context: str,
    web_context: str,
    conversation: list,
    chat_id: str
):
    """
    Generate an AI response using:
    - Uploaded document context
    - Optional web context
    - Conversation history
    """

    messages = [
        {
            "role": "system",
            "content": f"""
You are an AI Research Assistant.

Uploaded Document Context:
{context}

Web Search Context:
{web_context}

Instructions:

- Answer using the uploaded documents whenever possible.
- Use the web context only if the uploaded documents are insufficient.
- If both contain useful information, combine them.
- If neither contains the answer, answer using your own knowledge.
- Keep answers concise.
- Use bullet points where appropriate.
- Give code examples for programming questions.
"""
        }
    ]

    # Previous conversation
    messages.extend(conversation)

    # Current user message
    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content