from django.db import models


class Chamado(models.Model):
    titulo = models.CharField(max_length=200)
    solicitante = models.CharField(max_length=100)
    prioridade = models.IntegerField()  # 1 = Baixa, 2 = Média, 3 = Alta
    resolvido = models.BooleanField(default=False)

    def __str__(self):
        return f"#{self.id} - {self.titulo}"