from datetime import date, datetime
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models
from judge.models.base_model import BaseModel

class Competicao(BaseModel):


    nome =  models.CharField(max_length=200, validators=[MinLengthValidator(5)], verbose_name='Nome')

    slug = models.SlugField(unique=True, max_length=50,
                            validators= [MinLengthValidator(3)])
    descricao = models.TextField(max_length=1000,
                                 validators=[MinLengthValidator(5)], verbose_name='Descrição')
    url = models.URLField(verbose_name='URL', null=True, blank=True)
    termino = models.DateTimeField(verbose_name='Término')
    freeze = models.DateTimeField(verbose_name='Freeze',)
    publico = models.BooleanField(verbose_name= 'Publico', default= True)
    criado = models.DateTimeField(verbose_name='Criado', default=datetime.now)
    atualizado = models.DateTimeField(verbose_name='Atualizado', default=datetime.now)
    penalidade = models.IntegerField(validators=[MinValueValidator(0)], verbose_name='Penalidade')