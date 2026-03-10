from datetime import date

from MySQLdb import DATE
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models
from exemplo.models import BaseModel

class Usuario(BaseModel):
    nome = models.CharField(validators=[MinLengthValidator(20)], max_length=100)
    nascimento = models.DateField()
    cpf = models.CharField(validators=[MinLengthValidator(11)], max_length=11)
    responsavel = models.CharField(max_length=11)

    def clean(self):
        if self.nascimento > date.today():
            raise ValidationError({
                'nascimento': "A data de nascimento não dever ser maior do que a data de hoje",
                                   }
            )
