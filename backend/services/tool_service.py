from services.embedding_service import search_pdf
from services.tavily_service import search_web


def execute_tool(tool_name, arguments):

    if tool_name == "search_pdf":
        return search_pdf(arguments["query"], arguments["chat_id"])

    if tool_name == "search_web":
        return search_web(arguments["query"])

    return "Unknown tool"