from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent
from langchain.agents import AgentExecutor
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

from agents.research_agent import pdf_search_tool, web_search_tool

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

tools = [
    pdf_search_tool,
    web_search_tool
]


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an AI Research Assistant.

- Use the uploaded PDF whenever possible.
- Use the web only if the PDF doesn't contain the answer.
- Keep answers concise.
"""
        ),
        ("human", "{input}"),
         MessagesPlaceholder(variable_name="agent_scratchpad")
    ]
)

agent = create_tool_calling_agent(
    llm,
    tools,
    prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

def get_ai_response(user_message: str, chat_id: str):

    response = agent_executor.invoke(
        {
            "input": user_message,
            "config": {
                "configurable": {
                    "chat_id": chat_id
                }
            }
        }
    )

    return response["output"]