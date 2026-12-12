
import json
import random
from concurseiro.models import Pergunta, Resposta, Vinculo


class Service:

    def informar_desempenho(self, user):
        total = Pergunta.objects.count()
        dominadas = Resposta.objects.filter(user=user, correta=True).order_by("pergunta").values_list("pergunta", flat=True).distinct().count()
        progresso = dominadas * 100 / total if total else 0
        return json.dumps({
            'Total de Perguntas': total,
            'Respostas Corretas': Resposta.objects.filter(user=user, correta=True).count(),
            'Respostas Erradas': Resposta.objects.filter(user=user, correta=False).count(),
            'Perguntas Dominadas': dominadas,
            'Progresso': f'{progresso}%',
        })
    
    def proxima_pergunta(self, user):
        prova_ids = Vinculo.objects.filter(user=user).values("prova_id")
        qs = Pergunta.objects.filter(
            assunto__materia__prova_id__in=prova_ids
        ).distinct()
        if not qs.exists():
            return json.dumps({"erro": "Nenhuma pergunta vinculada ao usuário."}, ensure_ascii=False)
        i = random.randint(0, qs.count() - 1)
        pergunta = qs[i]
        Resposta.objects.create(user=user, pergunta=pergunta)
        return json.dumps(pergunta.serialize(), ensure_ascii=False)

    def registrar_resposta(self, user, opcao):
        resposta = Resposta.objects.filter(user=user).filter(opcao__isnull=True).order_by('id').last()
        if resposta:
            resposta.opcao = opcao
            resposta.correta = opcao == resposta.pergunta.gabarito
            resposta.save()
