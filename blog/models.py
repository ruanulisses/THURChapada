from django.db import models
from django.utils.timezone import now

# Create your models here.

class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    imagem = models.ImageField(upload_to="images/", blank=True, null=True)
    email = models.EmailField(max_length=100, unique=True)
    senha = models.CharField(max_length=255)


    def __str__(self):
        return self.nome



class Cidade(models.Model):
    """Modelo que representa uma cidade."""
    nome = models.CharField(max_length=100, unique=True)
    estado = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)
    populacao = models.PositiveIntegerField()
    area = models.CharField(max_length=10,help_text="Área em km²")
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome


class Roteiro(models.Model):
    """Modelo que representa um roteiro associado a uma cidade."""
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE, related_name='roteiros')
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    duracao = models.CharField(max_length=50)  # Ex: "1 dia", "2 horas", etc.
    data_criacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Roteiros'

    def __str__(self):
        return f"{self.titulo} - {self.cidade.nome}"


class ImagemCidade(models.Model):
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE, related_name='imagens')
    imagem = models.ImageField(upload_to='imagens_cidades/')





class Hotel(models.Model):
    """Modelo que representa um hotel associado a uma cidade."""
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE, related_name='hoteis')
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=255)
    telefone = models.CharField(max_length=15, blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)
    estrelas = models.PositiveIntegerField(default=1)  # Ex: 1 a 5 estrelas

    def __str__(self):
        return f"{self.nome} - {self.cidade.nome}"


class Restaurante(models.Model):
    """Modelo que representa um restaurante associado a uma cidade."""
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE, related_name='restaurantes')
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=255)
    telefone = models.CharField(max_length=15, blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)
    tipo_culinaria = models.CharField(max_length=100, blank=True, null=True)  # Ex: Italiana, Brasileira, etc.

    def __str__(self):
        return f"{self.nome} - {self.cidade.nome}"




class PontoTuristico(models.Model):
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE, related_name='pontos_turisticos')
    nome = models.CharField(max_length=100)
    nivel = models.CharField(max_length=100, default='valor_default') 
    tipo = models.CharField(max_length=100, default='valor_default')
    endereco = models.CharField(max_length=255, blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)
    horario_funcionamento = models.CharField(max_length=100, blank=True, null=True)
    entrada_gratuita = models.TextField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"{self.nome} - {self.cidade.nome}"


class ImagemPontoTuristico(models.Model):
    """Modelo que representa uma imagem associada a um ponto turístico."""
    ponto_turistico = models.ForeignKey(PontoTuristico, on_delete=models.CASCADE, related_name='imagens')
    imagem = models.ImageField(upload_to='imagens_pontos_turisticos/')
    def __str__(self):
        return f"Imagem de {self.ponto_turistico.nome}"
    
class ImagemHotel(models.Model):
    """Modelo que representa uma imagem associada a um ponto turístico."""
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='imagens')
    imagem = models.ImageField(upload_to='imagens_hotel/')
    def __str__(self):
        return f"Imagem de {self.hotel.nome}"