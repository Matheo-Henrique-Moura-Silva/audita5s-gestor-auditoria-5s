from django.db import models

# Create your models here.
class Filial(models.Model):
    nome = models.CharField(max_length=50)
    codigo = models.IntegerField()

    def __str__(self):
        return f"{self.codigo} - {self.nome}"

class Setor(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nome}"

class Local(models.Model):
    nome = models.CharField(max_length=50)
    filial = models.ForeignKey(Filial, on_delete=models.CASCADE)
    setor = models.ForeignKey(Setor, on_delete=models.CASCADE)
    #definir responsavel pelo local

    def __str__(self):
        return f"{self.nome}"
