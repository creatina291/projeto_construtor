from django.contrib import admin
from .models import Colaborador

# Register your models here.

@admin.register(Colaborador) 

class ColaboradorAdmin(admin.ModelAdmin): list_display = ('nome', 'matricula', 'cargo', 'ativo') 
search_fields = ('nome', 'matricula')

