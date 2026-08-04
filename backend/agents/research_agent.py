from langchain.tools import tool

from services.embedding_service import search_pdf
from services.tavily_service import search_web

@tool
def pdf_search_tool(query: str, chat_id: str):
    """
    Search uploaded documents for relevant information.
    """

    return search_pdf(query, chat_id)

@tool
def web_search_tool(query: str):
    """
    Search the live internet for recent information.
    """

    return search_web(query)