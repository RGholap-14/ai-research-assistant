from openai import OpenAI
import os
import json
from dotenv import load_dotenv

from services.tool_service import execute_tool

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

tools = [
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
- Always answer using the uploaded document context if it contains the answer.
- Use the web search tool only if the document context is insufficient.
- Combine document context and web results only when necessary.
- Keep answers concise.
"""
        }
    ]

    messages.extend(conversation)

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    assistant_message = response.choices[0].message

    # ---------------------------------------------------------
    # Tool Calling
    # ---------------------------------------------------------
    if assistant_message.tool_calls:

        tool_call = assistant_message.tool_calls[0]

        tool_name = tool_call.function.name

        arguments = json.loads(tool_call.function.arguments)

        print(f"Tool Selected: {tool_name}")

        tool_result = execute_tool(
            tool_name,
            arguments
        )

        # Add assistant tool call
        messages.append(
            {
                "role": "assistant",
                "content": assistant_message.content,
                "tool_calls": [
                    {
                        "id": tool_call.id,
                        "type": "function",
                        "function": {
                            "name": tool_name,
                            "arguments": tool_call.function.arguments
                        }
                    }
                ]
            }
        )

        # Add tool response
        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result
            }
        )

        # Final LLM response
        print(messages)
        final_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        ai_response = final_response.choices[0].message.content

    else:

        ai_response = assistant_message.content

    conversation.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    conversation.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )

    return ai_response