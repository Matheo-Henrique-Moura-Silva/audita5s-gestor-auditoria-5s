from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class Usuario(AbstractUser):
    filial = models.ForeignKey(
        'setores.Filial', on_delete=models.SET_NULL, null=True, blank=True, related_name='usuarios'
    )

class Funcao(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nome}"
