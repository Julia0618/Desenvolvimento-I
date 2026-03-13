from datetime import date
from django.contrib import admin
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models

from relacionamentos.models import BaseModel, Reporter


class Artigo(BaseModel):
    titulo = models.CharField(max_length=255,
                              validators=[MinLengthValidator(5)],
                              verbose_name='Titulo',
                              help_text='Titulo do artigo')
    data_publicacao = models.DateField(verbose_name='Publicação',
                                  help_text="Selecione a data de publicação",
                                  validators=[MinValueValidator(date.today)],
                                  )
    autor = models.ForeignKey(Reporter, verbose_name= "Reporter Autor",
                              help_text="Selecione o autor do artigo",
                              on_delete=models.CASCADE,)
    def clean(self):
        data_publicacao = self.data_publicacao
        data_publicacao.replace(year=data_publicacao.year - 18)
        if self.autor.data_nascimento > data_publicacao:
            raise ValidationError({'publicacao':"Reporter não possui idade minima para publicar"})

    def __str__(self):
        return self.titulo
## 1 para N
class ArtigoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_publicacao', 'autor')
    search_fields = ('titulo', 'data_publicacao')
    list_filter = ('data_publicacao', 'autor')