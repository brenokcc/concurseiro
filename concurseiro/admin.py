from django.contrib import admin

from .models import Prova, Vinculo, Assunto, Materia, Pergunta, Resposta


class VinculoInline(admin.TabularInline):
    model = Vinculo
    extra = 0


@admin.register(Prova)
class ProvaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)
    inlines = VinculoInline,


class AssuntoInline(admin.TabularInline):
    model = Assunto
    extra = 0


@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)
    inlines = [AssuntoInline]


@admin.register(Assunto)
class AssuntoAdmin(admin.ModelAdmin):
    list_display = ("id", "materia", "nome", "topico",  "subtopico", "perguntas")
    list_filter = ("materia",)
    search_fields = ("nome",)
    list_select_related = ("materia",)
    actions = "gerar_perguntas",

    def gerar_perguntas(self, request, queryset):
        for obj in queryset:
            obj.gerar_perguntas()

    def perguntas(self, obj):
        return obj.pergunta_set.count() if obj else 0


@admin.register(Pergunta)
class PerguntaAdmin(admin.ModelAdmin):
    list_display = ("id", "enunciado", "assunto")
    list_filter = ("assunto__materia", "assunto")
    search_fields = ("enunciado",)
    list_select_related = ("assunto",)


@admin.register(Resposta)
class RespostaAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "pergunta", "correta")
    list_filter = ("user", "correta", "pergunta__assunto__materia")
    search_fields = ("pergunta__enunciado",)
    list_select_related = ("pergunta",)
