from django.db import models
from django.contrib.auth.models import User
from blog.models import PontoTuristico


# Create your models here.

class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    foto = models.ImageField(upload_to='fotos_perfil/', blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True)
    endereco = models.TextField(blank=True)

    def __str__(self):
        return self.user.username


class Roteiro(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    partida = models.CharField(max_length=100)
    data_inicio = models.DateField()
    dias = models.PositiveIntegerField()
    experiencia = models.CharField(max_length=50)
    atracoes = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)
    
    pontos = models.ManyToManyField(PontoTuristico, blank=True)

    def __str__(self):
        return f"Roteiro de {self.usuario.username} - {self.partida}"


class RoteiroPonto(models.Model):
    roteiro = models.ForeignKey(Roteiro, on_delete=models.CASCADE)
    ponto = models.ForeignKey(PontoTuristico, on_delete=models.CASCADE)
    dia = models.PositiveIntegerField()
    
    class Meta:
        unique_together = ('roteiro', 'ponto')  # opcional, para não repetir ponto no mesmo roteiro


class Cidades(models.Model):
    nome = models.CharField(max_length=255)
    uf = models.CharField(max_length=2)  # Unidade Federativa (Estado)
    populacao = models.IntegerField(null=True, blank=True)  # População da cidade
    area = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # Área em km²
    codigo_ibge = models.IntegerField(null=True, blank=True)  # Código IBGE da cidade
    data_fundacao = models.DateField(null=True, blank=True)  # Data de fundação da cidade
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)  # Latitude
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)  # Longitude
    descricao = models.TextField(null=True, blank=True)  # Descrição da cidade
    site_oficial = models.URLField(null=True, blank=True)  # Site oficial da cidade
    imagem = models.ImageField(upload_to='cidades/', null=True, blank=True)  # Imagem da cidade

    def __str__(self):
        return self.nome



class Foto(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    foto = models.ImageField(upload_to='fotos_perfil/', blank=True, null=True)

    def __str__(self):
        return self.user.username