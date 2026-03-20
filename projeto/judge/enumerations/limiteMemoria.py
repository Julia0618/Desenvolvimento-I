from django.db import models

class LimiteMemoria(models.TextChoices):
    #CONSTANTE = "NOME NO BD" , "NOME PARA USUARIO"
    MB8 = '8MB', '8 MB'
    MB16 = '16MB', '16 MB'
    MB32 = '32MB', '32 MB'
    MB64 = '64MB', '64 MB'
    MB128 = '128MB', '128 MB'
    MB256 ='256MB' , '256 MB'
