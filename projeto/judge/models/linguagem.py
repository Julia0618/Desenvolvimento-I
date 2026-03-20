from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models
from judge.models.base_model import BaseModel

class Linguagem(BaseModel):
    nome = models.CharField(max_length=50,unique=True,
                            validators=[MinLengthValidator(5)],
                            verbose_name='Nome')
    slug = models.SlugField(unique=True, max_length=50,
                            validators=[MinLengthValidator(5)],
                            verbose_name='Slug')
    compilador = models.CharField(max_length=80,
                                  validators=[MinLengthValidator(5)],
                                  verbose_name='Compilador')
    versao = models.CharField(max_length=50,
                              validators=[MinLengthValidator(3)], verbose_name='Versão')
    multiplicador_tempo = models.FloatField(validators=[MinValueValidator(1.0)], verbose_name='Multiplicador Tempo')

    multiplicador_memoria= models.FloatField(validators=[MinValueValidator(1.0)], verbose_name='Multiplicador Memoria')

    ativo = models.BooleanField(default=True, verbose_name='Ativo')

    class Meta:
        verbose_name_plural = "Linguagens"
    def __str__(self):
        return f"Linguagem {self.nome} - versão {self.versao}"
