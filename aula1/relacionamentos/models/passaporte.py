from datetime import date

from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator

from relacionamentos.models import BaseModel, Pessoa
from django.db import models


class Passaporte(BaseModel):
    numero = models.CharField(max_length=10, unique=True,
                              validators=[MinLengthValidator(4)],
                              verbose_name="Numero do passaporte",
                              help_text="Digite o numero do passaporte")
    emissao = models.DateField(verbose_name="Data de emissao",
                               help_text="Selecione a data de emissao do passaporte",
                               validators=[MinValueValidator(date.today), MaxValueValidator(date.today)],) #nunca usar date.today()
    vencimento = models.DateField(verbose_name="Vencimento do passaporte",
                                  help_text= "Selecione o vencimento do passaporte",)
    # realiza a associação entre as classes (bidericional) 1:1
    pessoa = models.OneToOneField(Pessoa, help_text="Selecione o titular do passaporte",
                                  on_delete=models.CASCADE)

    def clean(self):
        if self.emissao >self.vencimento:
            raise ValidationError({
                'emissao':"Data não pode ser posterior ao vencimento",
                'vencimento':"Data não pode ser anterior a emissão",
            })
        if self.pessoa.data_nascimento > self.emissao:
            raise ValidationError({
                'emissao':"Data de emissão não pode ser posterior ao nascimento do titular"
            })