from django.http import JsonResponse
from .models import Livro

# Rota que mostra todos os livros
def listar_livros(request):
    livros = Livro.objects.all()
    dados = []
    for livro in livros:
        dados.append({
            'id': livro.id,
            'titulo': livro.titulo,
            'autor': livro.autor,
            'estado': livro.get_estado_display(),
            'descricao': livro.descricao
        })
    return JsonResponse(dados, safe=False, json_dumps_params={'ensure_ascii': False})

# Rota que mostra só os livros novos
def listar_livros_novos(request):
    livros_novos = Livro.objects.filter(estado='NOVO')
    dados = []
    for livro in livros_novos:
        dados.append({
            'id': livro.id,
            'titulo': livro.titulo,
            'autor': livro.autor,
            'descricao': livro.descricao
        })
    return JsonResponse(dados, safe=False, json_dumps_params={'ensure_ascii': False})