from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models
from datetime import date
from relacionamentos.models import BaseModel, Revista


class Reportagem(BaseModel):
    titulo = models.CharField(max_length=200,
                              validators=[MinLengthValidator(3)],
                              verbose_name="Titulo",
                              help_text="Insira o titulo da Reportagem")
    publicacao = models.DateField(verbose_name="Publicacao",
                                  validators=[MinValueValidator(date.today)],
                                  help_text="Selecione a data de publicação"
                                  )
    # Field para o relacionamento N para N simples
    # nos dois não pode
    revistas = models.ManyToManyField(Revista,
                                      help_text="Selecione as revistas nas quais a reportagem foi publicada")

    class Meta:
        verbose_name_plural = "Reportagens"