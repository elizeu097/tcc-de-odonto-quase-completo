from django.urls import path
from . import views

# Certifique-se de que o nome abaixo está exatamente assim (TUDO MINÚSCULO)
urlpatterns = [
    # Rota da lista de clínicas
    path('', views.lista_clinicas, name='lista_clinicas'),
    
    # Rota do login
    path('login/', views.login_view, name='login'),
    
    # Rota do Dashboard Profissional
    path('dashboard/<int:clinica_id>/', views.dashboard_clinica, name='dashboard_clinica'),
    
    # Rota do Portal do Paciente (Odontolon)
    path('meus-agendamentos/', views.meus_agendamentos, name='meus_agendamentos'),
]