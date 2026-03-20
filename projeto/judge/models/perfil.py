from datetime import date

from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator
from django.db import models
from judge.enumerations import Genero, Idioma
from judge.models.base_model import BaseModel

class Perfil(BaseModel):

    nascimento = models.DateField(verbose_name= "Data de Nascimento")
    #todo min: 10years
    pais = models.CharField(max_length=100, validators=[MinLengthValidator(3)], verbose_name= 'País')
    genero = models.TextField(choices=Genero, verbose_name="Gênero")
    pagina_pessoal = models.URLField(max_length=150,
                                     validators=[MinLengthValidator(15)],
                                     verbose_name="URL da Pagina pessoal", null=True,blank=True)
    biografia = models.TextField(null= True, blank=True,
                                 verbose_name="Biografia")
    idioma = models.TextField(choices=Idioma,
                              verbose_name="Idioma")
    premium = models.BooleanField(verbose_name="Premium",
                                  default=False)
    membro_desde = models.DateField(verbose_name="Membro Desde",
                                    default=date.today)
    instituicao = models.CharField(max_length=120, verbose_name="Instituição",
                                   validators=[MinLengthValidator(3)],)
    posicao_ranking = models.IntegerField(verbose_name="Ranking",
                                          validators=[MinValueValidator(1)],)
    resolvidos = models.IntegerField(verbose_name="Resolvidos", default=0,
                                          validators=[MinValueValidator(0)], )
    submetidos = models.IntegerField(verbose_name="Submetidos", default=0,
                                     validators=[MinValueValidator(0)], )
    treinador = models.BooleanField(verbose_name="Treinador",
                                    default=False)

    class Meta:
        verbose_name_plural = "Perfis"
    def __str__(self):
        return f"País: {self.pais} - Resolvidos: {self.resolvidos}"

    def clean(self):
        nascimento = self.nascimento
        if nascimento.year <= (date.today().year-10):
            if nascimento.month >= date.today().month:
                if nascimento.day > date.today().day:
                    raise ValidationError(
                        {'nascimento':"Idade miníma de 10 anos"})