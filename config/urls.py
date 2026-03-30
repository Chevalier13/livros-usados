from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('acervo.urls')), # Conecta com o arquivo que criamos no Passo 1
]