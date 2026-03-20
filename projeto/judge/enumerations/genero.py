from django.db import models

class Genero(models.TextChoices):
    #CONSTANTE = "NOME NO BD" , "NOME PARA USUARIO"
    MAN = 'MAN', 'Homem'
    WOMAN = 'WOMAN', 'Mulher'
    NON_BINARY = 'NON_BINARY', 'Não binario'
    NOT_INFORMED = 'NON_INFORMED','Não informado'