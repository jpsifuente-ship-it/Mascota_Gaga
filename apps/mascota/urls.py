from django.urls import path
from .views import MascotaListView, MascotaCreateView, MascotaUpdateView, MascotaDeleteView

app_name = 'mascota'
urlpatterns = [
    path('', MascotaListView.as_view(), name='mascota-list'),
    path('nuevo/', MascotaCreateView.as_view(), name='mascota-create'),
    path('<int:pk>/editar/', MascotaUpdateView.as_view(), name='mascota-update'),
    path('<int:pk>/eliminar/', MascotaDeleteView.as_view(), name='mascota-delete'),
]