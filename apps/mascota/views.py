from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from apps.mascota.models import Mascota

class MascotaListView(ListView):
    model = Mascota
    template_name = 'mascota/list.html'
    context_object_name = 'mascotas'

class MascotaCreateView(CreateView):
    model = Mascota
    template_name = 'mascota/create.html'
    fields = '__all__'
    success_url = reverse_lazy('mascota:mascota-list')

class MascotaUpdateView(UpdateView):
    model = Mascota
    template_name = 'mascota/update.html'
    fields = '__all__'
    success_url = reverse_lazy('mascota:mascota-list')

class MascotaDeleteView(DeleteView):
    model = Mascota
    template_name = 'mascota/delete.html'
    success_url = reverse_lazy('mascota:mascota-list')

