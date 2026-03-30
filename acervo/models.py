from django.db import models

class Livro(models.Model):
    ESTADO_CHOICES = [
        ('NOVO', 'Novo'),
        ('SEMI', 'Semi-novo'),
        ('USADO', 'Usado'),
        ('DANI', 'Danificado'),
    ]

    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    descricao = models.TextField(blank=True, null=True)
    
    estado = models.CharField(
        max_length=10, 
        choices=ESTADO_CHOICES, 
        default='USADO'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.autor}"