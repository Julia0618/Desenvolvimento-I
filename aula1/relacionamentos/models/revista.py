from django.core.validators import MaxLengthValidator, MinLengthValidator, MinValueValidator
from django.db import models

from relacionamentos.models import BaseModel


class Revista(BaseModel):
    nome = models.CharField('Nome da revista', max_length=100,validators=[MinLengthValidator(3)],
                            help_text='Nome da revista')
    edicao = models.IntegerField('Edicao',
                                 help_text='Edicao do revista',
                                 validators=[MinValueValidator(1)],)
    class Meta:
        unique_together = (('nome', 'edicao'),)