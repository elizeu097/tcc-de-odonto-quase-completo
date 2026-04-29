from django.db import models

class Clinica(models.Model):
    nome = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)
    lucro_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_atendimentos = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.nome} ({self.estado})"

class ItemEstoque(models.Model):
    clinica = models.ForeignKey(Clinica, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    quantidade = models.IntegerField()
    unidade = models.CharField(max_length=20, default='un')
    minimo_exigido = models.IntegerField(default=5)

    def __str__(self):
        return f"{self.nome} ({self.clinica.nome})"

class Consulta(models.Model):
    STATUS_CHOICES = [('Agendado', 'Agendado'), ('Em Atendimento', 'Em Atendimento'), ('Concluído', 'Concluído')]
    clinica = models.ForeignKey(Clinica, on_delete=models.CASCADE)
    paciente = models.CharField(max_length=100)
    horario = models.TimeField()
    procedimento = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Agendado')

    def __str__(self):
        return f"{self.horario} - {self.paciente}"

class RegistroAcesso(models.Model):
    usuario = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    acao = models.CharField(max_length=10) 
    data_hora = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario} - {self.acao}"