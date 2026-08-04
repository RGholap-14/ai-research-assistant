from email.mime import message

from openai import OpenAI
import os
from dotenv import load_dotenv
import json
from services.tool_service import execute_tool

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Conversation history
# conversation = [
#     {
#         "role": "system",
#         "content": """
# You are an AI Research Assistant.

# Rules:
# 1. Give accurate answers.
# 2. Keep answers concise.
# 3. Use bullet points.
# 4. If you don't know the answer, say "I don't know."
# 5. For programming questions, include a simple example.
# 6. Avoid using filler phrases like "As an AI language model" or "I am not sure."
# """
#     }
# ]


tools = [
    {
        "type": "function",
        "function": {
            "name": "search_pdf",
            "description": "Search uploaded PDF documents for relevant information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The user's search query"
                    },
                    "chat_id": {
                        "type": "string"
                    }
                },
                "required": ["query", "chat_id"],
                
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the live web for current information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The user's search query"
                    }
                },
                "required": ["query"]
            }
        }
    }
]


def get_ai_response(
    user_message: str,
    context: str,
    web_context: str,
    conversation: list,
    chat_id: str
):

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
- Prefer uploaded documents when they answer the question.
- Use web search only if needed.
- Combine both when appropriate.
- If neither has the answer, say so honestly.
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
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls:
        print("Tool Selected:")
        print(message.tool_calls[0].function.name)

        # Temporary response
        return "Tool call detected."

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

    # # Keep only recent messages
    # MAX_MESSAGES = 10

    # if len(conversation) > MAX_MESSAGES + 1:
    #     conversation[:] = [conversation[0]] + conversation[-MAX_MESSAGES:]

    return ai_response