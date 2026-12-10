from fastmcp import FastMCP
from service import Service

mcp = FastMCP("Concurseiro")
service = Service()

@mcp.tool(description="Informa o desempenho")
def informar_desempenho() -> str:
    return service.informar_desempenho()

@mcp.tool(description="Obtem a próxima pergunta")
def proxima_pergunta() -> str:
    return service.proxima_pergunta()

@mcp.tool(description="Registra a resposta da pergunta anterior")
def registrar_resposta(opcao: str):
    service.registrar_resposta(opcao)

if __name__ == "__main__":
    # Start an HTTP server on port 8000
    mcp.run(transport="http", host="127.0.0.1", port=8000)
