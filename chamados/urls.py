from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina),
    path("api/chamados/", views.chamados),
    path("api/chamados/<int:id>/", views.chamado_detalhe),
]