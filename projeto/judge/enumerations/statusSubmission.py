from django.db import models

class StatusSubmission(models.TextChoices):
    #CONSTANTE = "NOME NO BD" , "NOME PARA USUARIO"
    NOT_ANSWERED = 'NOT_ANSWERED','Not Answered'
    IN_QUEUE = 'IN_QUEUE','Em fila de execução'
    RUNNING = 'RUNNING','Execução'
    ACCEPTED = 'ACCEPTED','Aceito'
    WRONG_ANSWER = 'WRONG_ANSWER','Resposta Errada'
    TIME_LIMIT_EXCEEDED = 'TIME_LIMIT_EXCEEDED','Tempo Limite Excedido'
    MEMORY_LIMIT_EXCEEDED = 'MEMORY_LIMIT_EXCEEDED','Limite de Memoria Execedido'
    RUNTIME_ERROR = 'RUNTIME_ERROR', 'Error de Runtime'
    COMPILATION_ERROR = 'COMPILATION_ERROR', 'Error de Compilação'
    PRESENTATION_ERROR = 'PRESENTATION_ERROR', 'Erro de Apresentação'
    INTERNAL_ERROR = 'INTERNAL_ERROR', 'Erro Interno'
