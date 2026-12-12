from django.db import models
import oracle

class Prova(models.Model):
    nome = models.CharField(verbose_name='Nome', max_length=50)

    class Meta:
        verbose_name = "Prova"
        verbose_name_plural = "Provas"

    def __str__(self):
        return self.nome


class Vinculo(models.Model):
    user = models.CharField(verbose_name='User', db_index=True)
    prova = models.ForeignKey(Prova, verbose_name='Prova', on_delete=models.CASCADE, null=True)

    class Meta:
        verbose_name = "Vínculo"
        verbose_name_plural = "Vínculos"

    def __str__(self):
        return f'{self.user} - {self.prova}'


class Materia(models.Model):
    prova = models.ForeignKey(Prova, verbose_name='Prova', on_delete=models.CASCADE, null=True)
    nome = models.CharField(verbose_name='Nome', max_length=50)

    class Meta:
        verbose_name = "Matéria"
        verbose_name_plural = "Matérias"

    def __str__(self):
        return self.nome


class Assunto(models.Model):
    materia = models.ForeignKey(Materia, verbose_name='Matéria', on_delete=models.CASCADE)
    nome = models.CharField(verbose_name='Nome', max_length=255)
    topico = models.CharField(verbose_name='Tópico', max_length=255, null=True, blank=True)
    subtopico = models.CharField(verbose_name='Subtópico', max_length=255, null=True, blank=True)

    class Meta:
        verbose_name = "Assunto"
        verbose_name_plural = "Assuntos"

    def __str__(self):
        lista = [self.nome]
        if self.topico:
            lista.append(" - ")
            lista.append(self.topico)
            if self.subtopico:
                lista.append(self.subtopico)
        return " ".join(lista)

    def gerar_perguntas(self, quantidade=2):
        lista = oracle.gerar_perguntas(self, quantidade=quantidade)
        for item in lista:
            Pergunta.objects.create(
                assunto=self, enunciado=item["enunciado"],
                a=item["respostas"]["a"], b=item["respostas"]["b"],
                c=item["respostas"]["c"], d=item["respostas"]["d"],
                e=item["respostas"]["e"], gabarito=item["gabarito"],
                explicacao=item["explicacao"]
            )


class Pergunta(models.Model):
    assunto = models.ForeignKey(Assunto, verbose_name='Assunto', on_delete=models.CASCADE)

    enunciado = models.TextField(verbose_name='Enunciado')
    a = models.TextField(verbose_name='Opção A')
    b = models.TextField(verbose_name='Opção B')
    c = models.TextField(verbose_name='Opção C')
    d = models.TextField(verbose_name='Opção D')
    e = models.TextField(verbose_name='Opção E')

    gabarito = models.CharField(verbose_name='Gabarito', max_length=1)
    explicacao = models.TextField(verbose_name='Explicação')

    class Meta:
        verbose_name = "Pergunta"
        verbose_name_plural = "Perguntas"

    def serialize(self):
        return dict(enunciado=self.enunciado, respostas=dict(a=self.a, b=self.b, c=self.c, d=self.d, e=self.e), gabarito=self.gabarito, explicacao=self.explicacao)

    def __str__(self):
        return self.enunciado


class Resposta(models.Model):
    user = models.CharField(verbose_name='User', db_index=True)
    pergunta = models.ForeignKey(Pergunta, verbose_name='Pergunta', on_delete=models.CASCADE)
    opcao = models.CharField(verbose_name='Opção', max_length=1, null=True, blank=True)
    correta = models.BooleanField(verbose_name='Correta', null=True)

    class Meta:
        verbose_name = "Resposta"
        verbose_name_plural = "Respostas"
