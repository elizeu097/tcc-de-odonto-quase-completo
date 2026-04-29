from django.shortcust import render 
from django.http import HttpResponse
from config.firebase_app import db

def testar_firebase(request):
    #Criando um dado teste 
    doc_ref = db.collection('clinicas').document('odonto_teste')
    doc_ref.set({
        'nome': 'Minha Clínica Odonto'
        'status': 'Conectado com Django'
    })
    return HttpResponse("Dados enviados para o Firebase com sucesso!")