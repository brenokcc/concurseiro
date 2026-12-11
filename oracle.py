import os
import json
from openai import OpenAI

def gerar_perguntas(assunto, quantidade=2):

    client = OpenAI(
        api_key=os.environ["DEEPSEEK_KEY"],
        base_url="https://api.deepseek.com"
    )

    instruction = "Você é um assistente que retorna texto apenas no formato JSON usando o formato fornecido como exemplo."

    prompt = """
    Elabore %s perguntas objetivas sobre "%s", contendo cada pergunta 5 opções de resposta, o gabarito (resposta correta) e a explicação da resposta.
    A saída deve ser dada no formato JSON seguindo o exemplo abaixo:
    [{"enunciado": "Quanto é 2 + 2?", "respostas": {"a": "3", "b": "1", "c": "4", "d": "1", "e": "5"}, "gabarito": "c", "explicacao": ""}]
    Só faça perguntas das quais você tem certeza da resposta. Não invente resposta certa.
    """ % (quantidade, assunto)

    print(prompt)

    # Envia a pergunta para o modelo deepseek-flash
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": instruction},
            {"role": "user", "content": prompt}
        ],
        stream=False
    )

    perguntas = json.loads(response.choices[0].message.content)
    print(json.dumps(perguntas, indent=2, ensure_ascii=False))
    return perguntas
