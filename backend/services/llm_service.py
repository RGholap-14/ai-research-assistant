from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Conversation history
conversation = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI Research Assistant. "
            "Give concise answers. "
            "If you don't know the answer, say 'I don't know'."
        )
    }
]


def get_ai_response(user_message: str):
    conversation.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation
    )

    ai_response= response.choices[0].message.content

   # Save AI response
    conversation.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )


    return ai_response