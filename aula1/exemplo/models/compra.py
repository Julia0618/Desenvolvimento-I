from django.core.validators import MinLengthValidator
from django.forms import DateTimeField
from exemplo.models.base_model import BaseModel
from django.db import models
class Compra(BaseModel):

        data = models.DateField()
        hora = models.TimeField()
        valor = models.DecimalField(max_digits=7, decimal_places=2)
        quantidadeItens = models.IntegerField()
        peso = models.FloatField()
        descricao = models.TextField()
        cliente = models.CharField(max_length=50)
        cpf = models.CharField(max_length=11,
            validators=[MinLengthValidator(11)])

        def __str__(self):
                return f"Código: {self.id} - Data: {self.data} - Hora: {self.hora} - Cliente: {self.cliente}"