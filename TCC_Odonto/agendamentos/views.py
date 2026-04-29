from django.shortcuts import render

# 1. Lista de Clínicas (DentaFlow)
def lista_clinicas(request):
    clinicas = [
        {'id': 1, 'nome': 'DentaFlow - Unidade Centro', 'estado': 'PR'},
        {'id': 2, 'nome': 'DentaFlow - Unidade Sul', 'estado': 'SC'},
    ]
    
    # Lógica para excluir clínica se houver o parâmetro na URL
    excluir_id = request.GET.get('excluir')
    if excluir_id:
        clinicas = [c for c in clinicas if str(c['id']) != excluir_id]
        
    return render(request, 'agendamentos/lista_clinicas.html', {'clinicas': clinicas})

# 2. Tela de Login
def login_view(request):
    return render(request, 'agendamentos/login.html')

# 3. Dashboard Profissional
def dashboard_clinica(request, clinica_id):
    clinica = {
        'id': clinica_id, 
        'nome': 'DentaFlow Profissional', 
        'lucro_total': '4.850,00', 
        'total_atendimentos': 12
    }
    
    consultas = [
        {'id': 1, 'horario': '08:00', 'paciente': 'Carlos Alberto', 'procedimento': 'Avaliação', 'status': 'Concluído'},
        {'id': 2, 'horario': '09:30', 'paciente': 'Ana Paula', 'procedimento': 'Canal', 'status': 'Em Espera'},
    ]
    return render(request, 'agendamentos/dashboard.html', {'clinica': clinica, 'consultas': consultas})

# 4. Portal do Paciente (Odontolon - Meus Agendamentos)
def meus_agendamentos(request):
    # Dados fictícios para o seu TCC
    agendamentos = [
        {
            'id': 1, 
            'data': '12/04/2026', 
            'horario': '08:00', 
            'dentista': 'Dr. Odontolon', 
            'procedimento': 'Avaliação Geral', 
            'status': 'Confirmado'
        },
        {
            'id': 2, 
            'data': '20/05/2026', 
            'horario': '14:30', 
            'dentista': 'Dra. Silva', 
            'procedimento': 'Limpeza', 
            'status': 'Pendente'
        },
    ]
    
    contexto = {
        'paciente': 'Carlos Alberto', 
        'agendamentos': agendamentos
    }
    
    return render(request, 'agendamentos/meus_agendamentos.html', contexto)