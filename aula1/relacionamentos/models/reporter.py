from django.core.validators import MinLengthValidator, EmailValidator
from django.db import models
from datetime import date
from relacionamentos.models import Pessoa


class Reporter(Pessoa):

    email = models.EmailField(max_length=100,
                              validators=[MinLengthValidator(5)],
                              verbose_name='E-mail',
                              help_text='Insira o e-mail instituicional'
                              )

