from services.embedding_service import search_pdf
from services.tavily_service import search_web


def execute_tool(tool_name, arguments):

    if tool_name == "search_web":
        return search_web(arguments["query"])

    return "Unknown tool"