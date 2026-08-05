from langchain.tools import tool

from services.embedding_service import search_pdf
from services.tavily_service import search_web
from langchain_core.runnables import RunnableConfig


@tool
def pdf_search_tool(query: str, config: RunnableConfig):
    """
    Search uploaded documents for relevant information.
    """

    chat_id = config["configurable"]["chat_id"]
    return search_pdf(query, chat_id)

@tool
def web_search_tool(query: str):
    """
    Search the live internet for recent information.
    """

    return search_web(query)