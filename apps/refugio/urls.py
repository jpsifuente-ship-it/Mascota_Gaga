from django.urls import path
from .views import RefugioListView, RefugioCreateView, RefugioUpdateView, RefugioDeleteView

app_name = 'refugio'
urlpatterns = [
    path('', RefugioListView.as_view(), name='refugio-list'),
    path('nuevo/', RefugioCreateView.as_view(), name='refugio-create'),
    path('<int:pk>/editar/', RefugioUpdateView.as_view(), name='refugio-update'),
    path('<int:pk>/eliminar/', RefugioDeleteView.as_view(), name='refugio-delete'),
]