from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Conversation history
conversation = [
    {
        "role": "system",
        "content": """
You are an AI Research Assistant.

Rules:
1. Give accurate answers.
2. Keep answers concise.
3. Use bullet points.
4. If you don't know the answer, say "I don't know."
5. For programming questions, include a simple example.
6. Avoid using filler phrases like "As an AI language model" or "I am not sure."
"""
    }
]


def get_ai_response(user_message: str, context: str):

    messages = [
        {
            "role": "system",
            "content": f"""
Use the following context to answer the user's question.

Context:
{context}
"""
        }
    ] + conversation + [
        {
            "role": "user",
            "content": user_message
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    ai_response = response.choices[0].message.content

    # Save user message
    conversation.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    # Save AI response
    conversation.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )

    # Keep only recent messages
    MAX_MESSAGES = 10

    if len(conversation) > MAX_MESSAGES + 1:
        conversation[:] = [conversation[0]] + conversation[-MAX_MESSAGES:]

    return ai_response