from django.db import models

class Idioma(models.TextChoices):
    #CONSTANTE = "NOME NO BD" , "NOME PARA USUARIO"
    PT_BR = 'PT_BR', 'Português do Brasil'
    EN_US = 'EN_US', 'Inglês dos Eua'
    ES_ES = 'ES_ES', 'Espanhol da Espanha'