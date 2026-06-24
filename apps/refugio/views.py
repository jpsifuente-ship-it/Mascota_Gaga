from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from apps.refugio.models import Refugio

class RefugioListView(ListView):
    model = Refugio
    template_name = 'refugio/list.html'
    context_object_name = 'refugios'

class RefugioCreateView(CreateView):
    model = Refugio
    template_name = 'refugio/create.html'
    fields = '__all__'
    success_url = reverse_lazy('refugio:refugio-list')

class RefugioUpdateView(UpdateView):
    model = Refugio
    template_name = 'refugio/update.html'
    fields = '__all__'
    success_url = reverse_lazy('refugio:refugio-list')

class RefugioDeleteView(DeleteView):
    model = Refugio
    template_name = 'refugio/delete.html'
    success_url = reverse_lazy('refugio:refugio-list')

