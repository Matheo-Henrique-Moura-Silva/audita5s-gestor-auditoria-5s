from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

# Create your models here.
class Senso5S(models.TextChoices):
    SEIRI = "1S", "Seiri (Utilização)"
    SEITON = "2S", "Seiton (Organização)"
    SEISO = "3S", "Seiso (Limpeza)"
    SEIKETSU = "4S", "Seiketsu (Padronização)"
    SHITSUKE = "5S", "Shitsuke (Disciplina)"

class Pergunta(models.Model):
    senso = models.CharField(max_length=2, choices=Senso5S.choices)
    titulo = models.CharField(max_length=250)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"[{self.get_senso_display()}] {self.titulo}"

class RespostaPergunta(models.Model):
    pergunta_titulo = models.CharField(max_length=250)
    se_aplica = models.BooleanField(default=True)
    nota = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)])
    observacao = models.TextField(blank=True, null=True)

class FotoRespostaPergunta(models.Model):
    resposta = models.ForeignKey(
        RespostaPergunta,
        on_delete=models.CASCADE,
        related_name="fotos",
    )
    imagem = models.ImageField(upload_to=f"auditorias_{resposta.id}")
    criada_em = models.DateTimeField(auto_now_add=True)
    """
    Em um formulário com <input type="file" name="fotos" multiple>:
    for arquivo in request.FILES.getlist("fotos"):
    FotoRespostaAuditoria.objects.create(
        resposta=resposta,
        imagem=arquivo,
    )
    """
