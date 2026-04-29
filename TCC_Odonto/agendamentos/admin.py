from django.contrib import admin
from .models import Clinica, RegistroAcesso

# 1. Configuração visual da lista de Clínicas
class ClinicaAdmin(admin.ModelAdmin):
    # Exibe colunas de Nome e Estado lado a lado na tabela
    list_display = ('nome', 'estado')
    # Cria uma barra de pesquisa pelo nome da clínica
    search_fields = ('nome',)
    # Cria um filtro na lateral direita por Estado
    list_filter = ('estado',)

# 2. Registro dos modelos no painel
# Aqui conectamos a configuração (ClinicaAdmin) ao modelo (Clinica)
admin.site.register(Clinica, ClinicaAdmin)
admin.site.register(RegistroAcesso)