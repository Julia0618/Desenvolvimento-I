from django.contrib import admin
from exemplo.models import Categoria
from exemplo.models import Aluno
from exemplo.models import Compra
from exemplo.models import Problema
from exemplo.models import Pessoa

# Register your models here.
admin.site.register(Categoria)
admin.site.register(Aluno)
admin.site.register(Compra)
admin.site.register(Problema)
admin.site.register(Pessoa)

