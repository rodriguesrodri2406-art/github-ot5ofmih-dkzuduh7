from django.db import models
from django.conf import settings

class Time(models.Model):
    nome = models.CharField(max_length=255)
    cidade = models.CharField(max_length=255)
    criado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

class Jogador(models.Model):
    nome = models.CharField(max_length=255)
    nivel_estrelas = models.FloatField(default=0.5)
    ativo = models.BooleanField(default=True)
    organizador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Pelada(models.Model):
    STATUS_CHOICES = [
        ('agendada', 'Agendada'),
        ('em_andamento', 'Em Andamento'),
        ('encerrada', 'Encerrada'),
    ]
    titulo = models.CharField(max_length=255)
    data_hora = models.DateTimeField()
    local = models.CharField(max_length=255)
    duracao_minutos = models.IntegerField(default=60)
    jogadores_por_time = models.IntegerField(default=5)
    times_simultaneos = models.IntegerField(default=2)
    valor_por_jogador = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    organizador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='agendada')

    def __str__(self):
        return self.titulo

class PeladaJogador(models.Model):
    pelada = models.ForeignKey(Pelada, on_delete=models.CASCADE, related_name='inscritos')
    jogador = models.ForeignKey(Jogador, on_delete=models.CASCADE)
    ordem_chegada = models.IntegerField()
    presenca_confirmada = models.BooleanField(default=False)
    pagamento_confirmado = models.BooleanField(default=False)

    class Meta:
        ordering = ['ordem_chegada']
        unique_together = ('pelada', 'jogador')

    def __str__(self):
        return f"{self.jogador.nome} em {self.pelada.titulo}"
