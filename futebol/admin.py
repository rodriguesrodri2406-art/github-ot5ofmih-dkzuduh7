from django.contrib import admin
from .models import Time, Jogador, Pelada, PeladaJogador

@admin.register(Time)
class TimeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cidade', 'criado_por')
    list_filter = ('cidade', 'criado_por')
    search_fields = ('nome', 'cidade')

@admin.register(Jogador)
class JogadorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'nivel_estrelas', 'ativo', 'organizador', 'data_cadastro')
    list_filter = ('ativo', 'nivel_estrelas', 'organizador')
    search_fields = ('nome',)

@admin.register(Pelada)
class PeladaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_hora', 'local', 'status', 'organizador')
    list_filter = ('status', 'organizador', 'data_hora')
    search_fields = ('titulo', 'local')

@admin.register(PeladaJogador)
class PeladaJogadorAdmin(admin.ModelAdmin):
    list_display = ('pelada', 'jogador', 'ordem_chegada', 'presenca_confirmada', 'pagamento_confirmado')
    list_filter = ('presenca_confirmada', 'pagamento_confirmado')