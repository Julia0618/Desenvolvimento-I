from django.db import models

class Dificuldade(models.IntegerChoices):
    #CONSTANTE = "NOME NO BD" , "NOME PARA USUARIO"
    LV1 = 1, "Muito Fácil"
    LV2 = 2, "Fácil"
    LV3 = 3, "Básico"
    LV4 = 4, "Intermediário"
    LV5 = 5, "Intermediário Alto"
    LV6 = 6, "Dificil"
    LV7 = 7, "Muito Dificil"
    LV8 = 8, "Avançado"
    LV9 = 9, "Muito Avançado"
    LV10 = 10, "Perito"