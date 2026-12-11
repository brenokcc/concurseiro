import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "concurseiro.settings")
django.setup()

from fastmcp import FastMCP
from service import Service
from fastmcp.server.dependencies import get_http_request


instructions = """

"""
mcp = FastMCP("Concurseiro", instructions=instructions)
service = Service()

@mcp.tool(description="Informa o desempenho")
def informar_desempenho() -> str:
    user = get_http_request().path_params.get("user")
    return service.informar_desempenho(user)

@mcp.tool(description="Obtem a próxima pergunta")
def proxima_pergunta() -> str:
    user = get_http_request().path_params.get("user")
    return service.proxima_pergunta(user)

@mcp.tool(description="Registra a resposta da pergunta anterior")
def registrar_resposta(opcao: str):
    user = get_http_request().path_params.get("user")
    service.registrar_resposta(user, opcao)

if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8001, path="/{user}")
