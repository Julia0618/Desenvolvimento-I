from exemplo.models.base_model import BaseModel
from django.db import models

##Uma boa pratica é importar direto no init (eu vou usar essas classes fora do init do models)
class Categoria(BaseModel):
    nome = models.CharField(max_length=20)
    area = models.CharField(max_length=20,##um atributo opcional
                            null=True,
                            blank=True,
                            verbose_name="Área do conhecimento",
                            help_text="Informe a área do conhecimento segundo o padrão CAPES"
                            )
    instituicao = models.CharField(max_length=10, #não permite criar um atributo novo obrigatório
                               default="IFRS",
                               verbose_name= "Instituição",
                               help_text= "Digite a instituição, com no máximo 10 caracteres",
                                   )

##dar os comandos antes quando cria um novo campo de executar
    def __str__(self):
        return f"{self.id}: {self.nome} ({self.area}/{self.instituicao})"

##necessario fazer a migração com um comando: py manage.py migrate
##faz as alterações no banco de dados
##py manage.py makemigrations
##é necessario sempre fazer esses 2 comandos
#comando showmigrations e sqlmigrate
