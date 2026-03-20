from django.core.validators import MinLengthValidator
from django.db import models
from judge.models.base_model import BaseModel

class Categoria(BaseModel):
    nome = models.CharField(max_length=50,
                            validators=[MinLengthValidator(5)],
                            help_text='Digite o nome da categoria',
                            verbose_name='Nome')
    slug = models.SlugField(max_length=50, unique=True,
                            validators=[MinLengthValidator(5)],
                            verbose_name='Slug')
    descricao = models.TextField(null= True, blank=True,verbose_name="Descrição")

    def __str__(self):
        return f"{self.nome}"