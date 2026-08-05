from openai import OpenAI
import os
from dotenv import load_dotenv
import json

from services.embedding_service import search_pdf
from services.tavily_service import search_web
import json

from services.embedding_service import search_pdf
from services.tavily_service import search_web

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
    chat_id: str,
    context: str = "",
    web_context: str = "",
    conversation: list | None = None
):

    if conversation is None:
        conversation = []

    print("========== CONVERSATION ==========")
    print(conversation)
    print("==================================")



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

    print("========== MESSAGES ==========")

    for i, msg in enumerate(messages):
        print(i, msg)

    print("==============================")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        tool_args = getattr(tool_call.function, "parsed_arguments", None)

        if tool_args is None:
            tool_args = getattr(tool_call.function, "arguments", None)
            if isinstance(tool_args, str):
                try:
                    tool_args = json.loads(tool_args)
                except json.JSONDecodeError:
                    tool_args = {}

        if tool_args is None:
            tool_args = {}

        print("Tool Selected:")
        print(tool_name)
        print(tool_args)

        if tool_name == "search_pdf":
            query = tool_args.get("query")
            tool_chat_id = tool_args.get("chat_id", chat_id)
            tool_output = search_pdf(query, tool_chat_id)
        elif tool_name == "search_web":
            query = tool_args.get("query")
            tool_output = search_web(query)
        else:
            tool_output = f"Tool {tool_name} is not supported."

        return tool_output

    ai_response = message.content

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

    return ai_response