
import json
import random


class Service:
    
    def __init__(self):
        with open("perguntas.json") as file:
            self.perguntas = json.loads(file.read())

    def informar_desempenho(self):
        return json.dumps({
            'Total de Perguntas': 10,
            'Respostas Corretas': 2,
            'Respostas Erradas': 0,
        })
    
    def proxima_pergunta(self):
        i = random.randint(0, len(self.perguntas) - 1)
        return json.dumps(self.perguntas[i], ensure_ascii=False)

    def registrar_resposta(self, opcao):
        print(opcao)
    