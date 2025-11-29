from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Colaborador
from .forms import ColaboradorForm # Vamos criar este formulário a seguir


# Create your views here.

# Read (Listar)
class ColaboradorListView(ListView):
    model = Colaborador
    template_name = 'gestao/colaborador_list.html'
    context_object_name = 'colaboradores' # Nome da variável na lista
    queryset = Colaborador.objects.filter(ativo=True) # Apenas colaboradores ativos

# Create (Criar)
class ColaboradorCreateView(CreateView):
    model = Colaborador
    form_class = ColaboradorForm
    template_name = 'gestao/colaborador_form.html'
    success_url = reverse_lazy('colaborador_list') # Para onde vai após criar

# Update (Atualizar)
class ColaboradorUpdateView(UpdateView):
    model = Colaborador
    form_class = ColaboradorForm
    template_name = 'gestao/colaborador_form.html'
    success_url = reverse_lazy('colaborador_list')

# Delete (Excluir)
class ColaboradorDeleteView(DeleteView):
    model = Colaborador
    template_name = 'gestao/colaborador_confirm_delete.html'
    success_url = reverse_lazy('colaborador_list')



