"""
URL configuration for projeto_epi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# projeto_epi/urls.py
from django.contrib import admin
from django.urls import path, include # Adicione 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    # Diz ao Django para incluir todas as URLs de 'gestao.urls'
    # quando alguém acessar a raiz do site.
    path('', include('gestao.urls')), 
]

# gestao/urls.py
from django.urls import path
from .views import (
    ColaboradorListView,
    ColaboradorCreateView,
    ColaboradorUpdateView,
    ColaboradorDeleteView
)

urlpatterns = [
    # Rota para Listar (Read)
    path('colaboradores/', ColaboradorListView.as_view(), name='colaborador_list'),

    # Rota para Criar (Create)
    path('colaboradores/novo/', ColaboradorCreateView.as_view(), name='colaborador_create'),

    # Rota para Atualizar (Update)
    # <int:pk> significa que esperamos um ID (Primary Key) inteiro
    path('colaboradores/<int:pk>/editar/', ColaboradorUpdateView.as_view(), name='colaborador_update'),

    # Rota para Excluir (Delete)
    path('colaboradores/<int:pk>/excluir/', ColaboradorDeleteView.as_view(), name='colaborador_delete'),
]
