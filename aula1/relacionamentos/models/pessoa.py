from datetime import date

from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator
from django.db import models
from relacionamentos.validators.validador_cpf import validacao_cpf

from relacionamentos.models import BaseModel


class Pessoa(BaseModel):
    nome: models.CharField = models.CharField(max_length=100,
                                              help_text='Nome da pessoa',
                                              validators=[MinLengthValidator(5)]
                                              )
    data_nascimento = models.DateField(verbose_name='Data de nascimento',
                                       help_text='Selecione a data de nascimento',
                                       )
    cpf = models.CharField(max_length=11, unique=True,
                           verbose_name='CPF',
                           validators=[MinLengthValidator(11),validacao_cpf],
                           help_text='Insira um CPF válido',
                           )
    def __str__(self):
        return self.nome

    def clean(self):
        if self.data_nascimento > date.today():
            raise ValidationError({
                'data_nascimento': "A data de nascimento não deve ser maior do que a data de hoje",
            }
            )