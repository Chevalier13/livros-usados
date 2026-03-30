from django.urls import path
from . import views

urlpatterns = [
    path('livros/', views.listar_livros, name='listar_livros'),
    path('livros/novos/', views.listar_livros_novos, name='listar_livros_novos'),
]