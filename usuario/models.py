from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Usuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    picture = models.imagefield(upload_to='usuarios', blank=True, null=True)
    plano = models.ForeignKey('Plano', on_delete=models.SET_DEFAULT, default=1)

    def __str__(self):
        return self.user.username

class Plano(models.Model):
    nome = models.CharField(max_length=100)
    perido = modelsDecimalField(max_digits=5, decimal_places=2)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nome} - {self.valor}"

class Historico(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    data_consulta = models.DateTimeField()
    pontuacao = models.DecimalField(max_digits=5, decimal_places=2)
    tem_https = models.BooleanField(default=False)
    data_criacao_dominio = models.DateTimeField(null=True, blank=True)
    data_expiracao_dominio = models.DateTimeField(null=True, blank=True)
    ip_adress = models.CharField(max_length=45)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)

    def __str__(self):
        return f"Historico de {self.user.username} - {self.data_consulta}"


    
    



