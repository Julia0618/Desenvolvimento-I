from django.contrib import admin


from relacionamentos.models.pessoa import Pessoa
from relacionamentos.models.passaporte import Passaporte
from relacionamentos.models.reporter import Reporter
from relacionamentos.models import Artigo, ArtigoAdmin, Revista, Reportagem, Aluno, Disciplina, Matricula

# Register your models here.
admin.site.register(Pessoa)
admin.site.register(Passaporte)
admin.site.register(Reporter)
admin.site.register(Artigo, ArtigoAdmin)
admin.site.register(Revista)
admin.site.register(Reportagem)
admin.site.register(Aluno)
admin.site.register(Disciplina)
admin.site.register(Matricula)


