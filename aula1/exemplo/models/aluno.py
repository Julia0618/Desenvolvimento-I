from exemplo.models.base_model import BaseModel
from django.db import models


class Aluno(BaseModel):
    nome = models.CharField(max_length=20)
    email = models.EmailField(null=True,
                            blank=True)
    curso = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.id}: {self.nome} ({self.curso} - {self.email})"